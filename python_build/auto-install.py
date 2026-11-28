#!/usr/bin/env python3
"""
auto_install.py - make sure Python modules are installed, whatever the system.

Use it at the top of your script, BEFORE importing the modules:

    import auto_install
    auto_install.ensure_modules({"requests": "requests"})   # {import_name: pip_name}
    import requests

Or run it directly:

    python3 auto_install.py                      # installs everything in REQUIRED below
    python3 auto_install.py requests colorama    # installs these
    python3 auto_install.py bs4:beautifulsoup4   # import_name:pip_name when they differ

Fallback order (stops at the first one that works, verified by really importing):
  1. already installed / already in the private venv
  2. pip (python -m pip, pip3, pip, py -m pip), then pip --user
  3. uv pip
  4. bootstrap pip (ensurepip, then get-pip.py) and retry
  5. private virtualenv in your home folder (fixes "externally-managed-environment",
     NixOS, Debian/Ubuntu/Arch/Fedora PEP 668 errors, missing permissions)
  6. pip --break-system-packages (last pip resort, touches system python)
  7. system package manager (apt, dnf, yum, pacman, apk, zypper, xbps, pkg)
  8. NixOS / nix: re-run this script inside nix-shell with the packages
"""

import importlib
import os
import platform
import shlex
import shutil
import site
import subprocess
import sys
import sysconfig
import tempfile
import urllib.request


# ----------------------------------------------------------------------------
# Edit these
# ----------------------------------------------------------------------------
REQUIRED = {
    "requests": "requests",   # import_name: pip_name
}
APP_NAME = "unlockr"          # used for the private venv folder name
ALLOW_NIX_REEXEC = True       # last resort on NixOS: re-run inside nix-shell
TIMEOUT = 600                 # seconds per install command
VERBOSE = os.environ.get("AUTO_INSTALL_VERBOSE") == "1"

# ----------------------------------------------------------------------------
# Helpers
# ----------------------------------------------------------------------------


def log(kind, msg):
    print(f"[{kind}] {msg}", flush=True)


def short_err(out):
    lines = [l.strip() for l in (out or "").splitlines() if l.strip()]
    return (lines[-1][:140] if lines else "no output")


def run(cmd, timeout=TIMEOUT, env=None):
    """Run a command. Returns (ok, combined_output). Never raises."""
    try:
        p = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            universal_newlines=True,
            timeout=timeout,
            env=env,
        )
        return p.returncode == 0, p.stdout or ""
    except FileNotFoundError:
        return False, f"command not found: {cmd[0]}"
    except subprocess.TimeoutExpired:
        return False, "timed out"
    except OSError as e:
        return False, str(e)


def is_importable(name):
    importlib.invalidate_caches()
    try:
        importlib.import_module(name)
        return True
    except Exception:
        return False


# ----------------------------------------------------------------------------
# Environment detection
# ----------------------------------------------------------------------------


def read_os_release():
    data = {}
    for path in ("/etc/os-release", "/usr/lib/os-release"):
        try:
            with open(path) as f:
                for line in f:
                    if "=" in line:
                        k, v = line.strip().split("=", 1)
                        data[k] = v.strip('"')
            break
        except OSError:
            continue
    return data


def detect_env():
    osr = read_os_release()
    distro = osr.get("ID", "").lower()
    like = osr.get("ID_LIKE", "").lower()
    try:
        ext = os.path.exists(os.path.join(sysconfig.get_path("stdlib"), "EXTERNALLY-MANAGED"))
    except Exception:
        ext = False
    return {
        "system": platform.system(),  # Linux, Darwin, Windows
        "distro": distro,
        "like": like,
        "is_nixos": distro == "nixos" or os.path.exists("/etc/NIXOS"),
        "has_nix": bool(shutil.which("nix-shell")),
        "is_termux": "com.termux" in os.environ.get("PREFIX", "") or os.path.isdir("/data/data/com.termux"),
        "is_wsl": "microsoft" in platform.release().lower(),
        "in_venv": sys.prefix != getattr(sys, "base_prefix", sys.prefix) or hasattr(sys, "real_prefix"),
        "is_root": hasattr(os, "geteuid") and os.geteuid() == 0,
        "externally_managed": ext,
    }


ENV = detect_env()

# ----------------------------------------------------------------------------
# Private venv (the most reliable fix for locked-down systems)
# ----------------------------------------------------------------------------

if os.name == "nt":
    _base = os.environ.get("LOCALAPPDATA") or os.path.expanduser("~")
    VENV_DIR = os.path.join(_base, APP_NAME, "venv")
else:
    VENV_DIR = os.path.join(os.path.expanduser("~"), ".local", "share", APP_NAME, "venv")

_venv_paths_cache = None


def venv_python():
    sub = ("Scripts", "python.exe") if os.name == "nt" else ("bin", "python")
    return os.path.join(VENV_DIR, *sub)


def venv_site_dirs():
    global _venv_paths_cache
    if _venv_paths_cache is not None:
        return _venv_paths_cache
    vpy = venv_python()
    dirs = []
    if os.path.exists(vpy):
        code = (
            "import sysconfig;p=sysconfig.get_paths();"
            "print(p['purelib']);print(p['platlib'])"
        )
        ok, out = run([vpy, "-c", code], timeout=60)
        if ok:
            for line in out.splitlines():
                line = line.strip()
                if line and os.path.isdir(line) and line not in dirs:
                    dirs.append(line)
    _venv_paths_cache = dirs
    return dirs


def refresh_paths():
    """Make freshly installed modules visible to the running interpreter."""
    try:
        us = site.getusersitepackages()
        if us and os.path.isdir(us) and us not in sys.path:
            site.addsitedir(us)
    except Exception:
        pass
    for d in venv_site_dirs():
        if d not in sys.path:
            site.addsitedir(d)
    importlib.invalidate_caches()


def reset_venv_cache():
    global _venv_paths_cache
    _venv_paths_cache = None


# ----------------------------------------------------------------------------
# pip bootstrapping
# ----------------------------------------------------------------------------


def pip_works(python=None):
    ok, _ = run([python or sys.executable, "-m", "pip", "--version"], timeout=60)
    return ok


def download_get_pip():
    try:
        with urllib.request.urlopen("https://bootstrap.pypa.io/get-pip.py", timeout=30) as r:
            data = r.read()
        fd, path = tempfile.mkstemp(suffix="_get-pip.py")
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        return path
    except Exception as e:
        log("-", f"could not download get-pip.py: {e}")
        return None


def run_get_pip(python, flags):
    path = download_get_pip()
    if not path:
        return False
    try:
        ok, out = run([python, path] + flags)
        if not ok:
            log("-", f"get-pip.py {' '.join(flags)}: {short_err(out)}")
        return ok and pip_works(python)
    finally:
        try:
            os.remove(path)
        except OSError:
            pass


def ensure_pip():
    """Try to get a working pip for this interpreter. True if pip works afterwards."""
    if pip_works():
        return True
    log("*", "pip is missing, trying to bootstrap it")
    for cmd in (
        [sys.executable, "-m", "ensurepip", "--upgrade"],
        [sys.executable, "-m", "ensurepip", "--user"],
    ):
        run(cmd, timeout=120)
        if pip_works():
            log("+", "pip bootstrapped with ensurepip")
            return True
    for flags in ([], ["--user"], ["--user", "--break-system-packages"]):
        if run_get_pip(sys.executable, flags):
            log("+", "pip bootstrapped with get-pip.py")
            return True
    log("-", "could not bootstrap pip")
    return False


def pip_launchers():
    out = [[sys.executable, "-m", "pip"]]
    for name in ("pip3", "pip", "pip%d.%d" % sys.version_info[:2]):
        p = shutil.which(name)
        if p and [p] not in out:
            out.append([p])
    if os.name == "nt" and shutil.which("py"):
        out.append(["py", "-m", "pip"])
    return out


def pip_cmds(pkg, flags):
    base = ["install", "--disable-pip-version-check"]
    return [l + base + flags + [pkg] for l in pip_launchers()]


def uv_cmds(pkg, flags):
    uv = shutil.which("uv")
    if not uv:
        return []
    return [[uv, "pip", "install", "--python", sys.executable] + flags + [pkg]]


def try_cmds(mod, cmds, label):
    for cmd in cmds:
        ok, out = run(cmd)
        refresh_paths()
        if ok and is_importable(mod):
            log("+", f"{mod}: installed via {label}")
            return True
        log("-", f"{mod}: {label} failed ({short_err(out)})")
        if VERBOSE:
            print(out)
    return False


# ----------------------------------------------------------------------------
# Private venv install
# ----------------------------------------------------------------------------


def make_venv():
    vpy = venv_python()
    if os.path.exists(vpy):
        return True
    try:
        os.makedirs(os.path.dirname(VENV_DIR), exist_ok=True)
    except OSError as e:
        log("-", f"cannot create {VENV_DIR}: {e}")
        return False
    attempts = [[sys.executable, "-m", "venv", VENV_DIR]]
    attempts.append([sys.executable, "-m", "virtualenv", VENV_DIR])
    if shutil.which("virtualenv"):
        attempts.append(["virtualenv", "-p", sys.executable, VENV_DIR])
    if shutil.which("uv"):
        attempts.append(["uv", "venv", "--python", sys.executable, VENV_DIR])
    for cmd in attempts:
        ok, out = run(cmd, timeout=300)
        if os.path.exists(vpy):
            log("+", f"created private venv at {VENV_DIR}")
            return True
        log("-", f"venv attempt failed ({short_err(out)})")
    return False


def venv_install(mod, pkg):
    if not make_venv():
        return False
    vpy = venv_python()
    cmds = [[vpy, "-m", "pip", "install", "--disable-pip-version-check", pkg]]
    uv = shutil.which("uv")
    if uv:
        cmds.append([uv, "pip", "install", "--python", vpy, pkg])
    for cmd in cmds:
        ok, out = run(cmd)
        if ok:
            break
        log("-", f"{mod}: venv install failed ({short_err(out)})")
    else:
        # venv exists but has no pip: bootstrap it
        if not pip_works(vpy) and run_get_pip(vpy, []):
            ok, out = run([vpy, "-m", "pip", "install", "--disable-pip-version-check", pkg])
        else:
            ok = False
    reset_venv_cache()
    refresh_paths()
    if ok and is_importable(mod):
        log("+", f"{mod}: installed in private venv ({VENV_DIR})")
        return True
    return False


# ----------------------------------------------------------------------------
# System package managers
# ----------------------------------------------------------------------------


def with_privileges(cmd):
    if ENV["is_termux"] or os.name == "nt":
        return cmd
    if ENV["is_root"]:
        return cmd
    for tool, args in (("sudo", ["sudo", "-n"]), ("doas", ["doas", "-n"])):
        if shutil.which(tool):
            return args + cmd
    return None  # cannot escalate without a password prompt


def system_pkg_cmds(pkg):
    n = pkg.lower().replace("_", "-")
    cmds = []
    if shutil.which("apt-get"):
        cmds.append(("apt", ["apt-get", "install", "-y", f"python3-{n}"], ["apt-get", "update"]))
    if shutil.which("dnf"):
        cmds.append(("dnf", ["dnf", "install", "-y", f"python3-{n}"], None))
    elif shutil.which("yum"):
        cmds.append(("yum", ["yum", "install", "-y", f"python3-{n}"], None))
    if shutil.which("pacman"):
        cmds.append(("pacman", ["pacman", "-S", "--noconfirm", "--needed", f"python-{n}"], None))
    if shutil.which("apk"):
        cmds.append(("apk", ["apk", "add", f"py3-{n}"], None))
    if shutil.which("zypper"):
        cmds.append(("zypper", ["zypper", "--non-interactive", "install", f"python3-{n}"], None))
    if shutil.which("xbps-install"):
        cmds.append(("xbps", ["xbps-install", "-y", f"python3-{n}"], None))
    if ENV["is_termux"] and shutil.which("pkg"):
        cmds.append(("termux pkg", ["pkg", "install", "-y", f"python-{n}"], None))
    return cmds


def system_install(mod, pkg):
    for label, cmd, pre in system_pkg_cmds(pkg):
        full = with_privileges(cmd)
        if full is None:
            log("-", f"{label}: needs root or passwordless sudo, skipping")
            continue
        ok, out = run(full)
        if not ok and pre:
            prefull = with_privileges(pre)
            if prefull:
                run(prefull)
                ok, out = run(full)
        refresh_paths()
        if ok and is_importable(mod):
            log("+", f"{mod}: installed via {label}")
            return True
        log("-", f"{mod}: {label} failed ({short_err(out)})")
    return False


# ----------------------------------------------------------------------------
# Main install logic
# ----------------------------------------------------------------------------


def install_one(mod, pkg):
    if is_importable(mod):
        return True
    refresh_paths()
    if is_importable(mod):
        log("+", f"{mod}: found in {'private venv' if venv_site_dirs() else 'user site'}")
        return True

    log("*", f"{mod}: not installed, trying to install '{pkg}'")

    # 1. normal pip, then --user
    if try_cmds(mod, pip_cmds(pkg, []), "pip"):
        return True
    if try_cmds(mod, pip_cmds(pkg, ["--user"]), "pip --user"):
        return True

    # 2. uv
    if try_cmds(mod, uv_cmds(pkg, []), "uv pip"):
        return True

    # 3. no pip at all? bootstrap and retry
    if not pip_works() and ensure_pip():
        if try_cmds(mod, pip_cmds(pkg, []), "pip (after bootstrap)"):
            return True
        if try_cmds(mod, pip_cmds(pkg, ["--user"]), "pip --user (after bootstrap)"):
            return True

    # 4. private venv (fixes externally-managed / NixOS / permission problems)
    if venv_install(mod, pkg):
        return True

    # 5. pip --break-system-packages (touches the system python, so it is late)
    if try_cmds(mod, pip_cmds(pkg, ["--break-system-packages"]), "pip --break-system-packages"):
        return True
    if try_cmds(mod, pip_cmds(pkg, ["--user", "--break-system-packages"]),
                "pip --user --break-system-packages"):
        return True
    if try_cmds(mod, uv_cmds(pkg, ["--break-system-packages"]), "uv pip --break-system-packages"):
        return True

    # 6. system package manager
    if system_install(mod, pkg):
        return True

    return False


def nix_reexec(packages):
    """Last resort: re-run this script inside nix-shell with the packages available."""
    if not (ALLOW_NIX_REEXEC and (ENV["is_nixos"] or ENV["has_nix"])):
        return
    if os.environ.get("AUTO_INSTALL_NIX") == "1":
        return  # already inside the nix-shell attempt, avoid loops
    if not shutil.which("nix-shell"):
        return
    if not sys.argv or not os.path.isfile(sys.argv[0]):
        return
    names = " ".join(p.lower().replace("_", "-") for p in packages)
    expr = f"python3.withPackages (ps: with ps; [ {names} ])"
    inner = " ".join(shlex.quote(a) for a in ["python3"] + sys.argv)
    log("*", "trying nix-shell as a last resort")
    env = dict(os.environ)
    env["AUTO_INSTALL_NIX"] = "1"
    try:
        rc = subprocess.call(["nix-shell", "-p", expr, "--run", inner], env=env)
    except OSError as e:
        log("-", f"nix-shell failed: {e}")
        return
    sys.exit(rc)


def manual_help(missing):
    pkgs = " ".join(missing.values())
    log("!", "Automatic install failed. Do it by hand:")
    if ENV["is_nixos"] or ENV["has_nix"]:
        names = " ".join(p.lower().replace("_", "-") for p in missing.values())
        print(f"    nix-shell -p 'python3.withPackages (ps: with ps; [ {names} ])'")
    if ENV["externally_managed"] or ENV["system"] == "Linux":
        print(f"    python3 -m venv ~/venv && ~/venv/bin/pip install {pkgs}")
        print(f"    ~/venv/bin/python <your_script>.py")
    if ENV["system"] == "Windows":
        print(f"    py -m pip install {pkgs}")
    else:
        print(f"    python3 -m pip install --user {pkgs}")
    print("    Set AUTO_INSTALL_VERBOSE=1 and re-run to see the full error output.")


def ensure_modules(modules=None, exit_on_fail=True):
    """
    modules: {import_name: pip_name}. Returns True when everything is importable.
    Exits the program with code 1 on failure unless exit_on_fail=False.
    """
    modules = modules or REQUIRED
    log("*", f"system: {ENV['system']} {ENV['distro'] or ''} | python {platform.python_version()}"
        f"{' | NixOS' if ENV['is_nixos'] else ''}{' | Termux' if ENV['is_termux'] else ''}"
        f"{' | WSL' if ENV['is_wsl'] else ''}{' | venv' if ENV['in_venv'] else ''}")
    refresh_paths()
    missing = {}
    for mod, pkg in modules.items():
        if not install_one(mod, pkg):
            missing[mod] = pkg
    if not missing:
        log("+", "all modules ready")
        return True

    nix_reexec(list(modules.values()))
    manual_help(missing)
    if exit_on_fail:
        sys.exit(1)
    return False


if __name__ == "__main__":
    wanted = {}
    for arg in sys.argv[1:]:
        if ":" in arg:
            m, p = arg.split(":", 1)
        else:
            m = p = arg
        wanted[m] = p
    ok = ensure_modules(wanted or REQUIRED, exit_on_fail=False)
    sys.exit(0 if ok else 1)
