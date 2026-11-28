<div align="center">

<h1>
  <img src="https://i.ibb.co/n8KMYXry/1000007325-removebg-preview.png" alt="Unlockr logo" width="80" align="center">
  &nbsp;Unlockr
</h1>

<p><b>Find where a username exists across the web, with results you can trust.</b></p>

<p>
  <img src="https://img.shields.io/badge/license-MIT-FFB020?style=for-the-badge&labelColor=0D1B2A" alt="MIT license">
  <img src="https://img.shields.io/badge/python-3.8%2B-FFB020?style=for-the-badge&labelColor=0D1B2A&logo=python&logoColor=FFB020" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/platform-Linux%20%7C%20Windows%20%7C%20Web-FFB020?style=for-the-badge&labelColor=0D1B2A" alt="Platforms">
  <img src="https://img.shields.io/badge/open%20source-yes-FFB020?style=for-the-badge&labelColor=0D1B2A" alt="Open source">
  <img src="https://img.shields.io/badge/price-free-FFB020?style=for-the-badge&labelColor=0D1B2A" alt="Free">
  <a href="#-donate"><img src="https://img.shields.io/badge/donate-Monero%20(XMR)-FF6600?style=for-the-badge&logo=monero&logoColor=white&labelColor=0D1B2A" alt="Donate with Monero"></a>
</p>

<p>
  <a href="#-install"><b>Install</b></a> &nbsp;•&nbsp;
  <a href="#-usage"><b>Usage</b></a> &nbsp;•&nbsp;
  <a href="#-virustotal-scans"><b>VirusTotal</b></a> &nbsp;•&nbsp;
  <a href="#-donate"><b>Donate</b></a> &nbsp;•&nbsp;
  <a href="#-contact--support"><b>Contact</b></a>
</p>

<h3>⭐ If Unlockr helps you, please star the repo. It's free and it helps more people find the project. ⭐</h3>

</div>

---

## 🔎 Description

**Unlockr** is a free, open source OSINT tool that checks whether a username exists across hundreds of websites and social networks.

Most username checkers make one guess per site, so they report a lot of fake hits. Unlockr runs **three independent checks on every site** and only reports an account as found when the checks agree:

1. **HTTP status code:** does the profile page return `200`?
2. **Page content:** is the site's "user not found" text missing from the page?
3. **Final URL:** does the request still end on the profile URL, with no redirect to a homepage or error page?

The result is far fewer false positives than single-check tools.

### Features

- ✅ **3-signal verification** on every site for accurate results
- 🌐 **500+ sites** supported
- 🐍 **Python build** (command line) for Linux and Windows
- 🖥️ **Web build** that runs in your browser
- 🧩 **Auto-installer** (`auto_install.py`) that sets up dependencies on any system, including NixOS
- 🎨 **Clean interface** with a startup banner
- 🆓 **Free and open source**, with no accounts or API keys

### Example output

```text
[+] torvalds Found at GitHub
[-] zzzxqwv998877aa Not found at GitHub
```

> [!NOTE]
> Unlockr only checks publicly available information. It cannot bypass privacy settings or access private accounts.

---

## 📑 Table of Contents

- [Description](#-description)
- [Install](#-install)
  - [Get the code](#get-the-code)
  - [Auto-install (any system)](#auto-install-any-system)
  - [Ubuntu-based distros](#ubuntu-based-distros)
  - [Debian-based distros](#debian-based-distros)
  - [Arch / AUR-based distros](#arch--aur-based-distros)
  - [NixOS](#nixos)
  - [Windows](#windows)
- [Usage](#-usage)
- [Web build](#-web-build)
- [VirusTotal scans](#-virustotal-scans)
- [Troubleshooting](#-troubleshooting)
- [Ethical use](#-ethical-use)
- [Contributing](#-contributing)
- [Donate](#-donate)
- [Contact & support](#-contact--support)
- [License](#-license)

---

## 📦 Install

You need **Python 3.8 or newer** and **git**. Pick the section for your system.

### Get the code

```bash
git clone https://github.com/YOUR-USERNAME/unlockr.git
cd unlockr/python_build
```



### Auto-install (any system)

The easiest way on any system is the included **`auto_install.py`**. It installs the modules Unlockr needs and falls back through other methods when one fails, so it works even when `pip` is broken or locked.

```bash
python3 auto_install.py
python3 build.py
```

**What it tries, in order:**

1. pip (`python -m pip`, `pip3`, `pip`), then `pip --user`
2. `uv pip`
3. Bootstraps pip (`ensurepip`, then `get-pip.py`) and retries
4. A private virtual environment in your home folder (fixes the "externally-managed-environment" error)
5. `pip --break-system-packages`
6. Your system package manager (apt, dnf, yum, pacman, apk, zypper, xbps, Termux pkg)
7. On NixOS, re-runs itself inside `nix-shell`

If it created a private venv, run Unlockr with that Python:

```bash
~/.local/share/unlockr/venv/bin/python build.py
```

On Windows the venv is at `%LOCALAPPDATA%\unlockr\venv`.

You can also use it inside your own scripts. Put these lines **above** `import requests`:

```python
import auto_install
auto_install.ensure_modules({"requests": "requests"})  # {import_name: pip_name}
import requests
```

---

<details open>
<summary><h3>🟠 Ubuntu-based distros</h3></summary>

Works on Ubuntu, Linux Mint, Pop!_OS, elementary OS, Zorin OS, and similar.

```bash
sudo apt update
sudo apt install -y git python3 python3-pip python3-venv python3-requests
git clone https://github.com/YOUR-USERNAME/unlockr.git
cd unlockr/python_build
python3 build.py
```

Newer Ubuntu releases block `pip install` system-wide (PEP 668). If you want pip instead of the apt package, use a virtual environment:

```bash
python3 -m venv ~/unlockr-venv
source ~/unlockr-venv/bin/activate
pip install requests
python build.py
```

Or let the auto-installer handle it:

```bash
python3 auto_install.py
```

</details>

<details>
<summary><h3>🔴 Debian-based distros</h3></summary>

Works on Debian, Kali, Parrot, MX Linux, Raspberry Pi OS, and similar.

```bash
sudo apt update
sudo apt install -y git python3 python3-pip python3-venv python3-requests
git clone https://github.com/YOUR-USERNAME/unlockr.git
cd unlockr/python_build
python3 build.py
```

If `python3-requests` is not available or too old, use a virtual environment:

```bash
python3 -m venv ~/unlockr-venv
source ~/unlockr-venv/bin/activate
pip install requests
python build.py
```

Or run the auto-installer:

```bash
python3 auto_install.py
```

<!-- If you publish a .deb release, add: sudo dpkg -i unlockr_VERSION_all.deb -->

</details>

<details>
<summary><h3>🔵 Arch / AUR-based distros</h3></summary>

Works on Arch, Manjaro, EndeavourOS, Garuda, CachyOS, and similar.

```bash
sudo pacman -S --needed git python python-pip python-requests
git clone https://github.com/YOUR-USERNAME/unlockr.git
cd unlockr/python_build
python build.py
```

Arch marks system Python as externally managed, so use the pacman package above, or a virtual environment if you want pip:

```bash
python -m venv ~/unlockr-venv
source ~/unlockr-venv/bin/activate
pip install requests
python build.py
```

Or run the auto-installer:

```bash
python auto_install.py
```

<!-- If you publish to the AUR, add: yay -S unlockr   (or: paru -S unlockr) -->

</details>

<details>
<summary><h3>❄️ NixOS</h3></summary>

NixOS does not use a normal global `pip`, so pick **one** of these three methods.

**Method 1: `nix-shell` (quickest, nothing is installed permanently)**

```bash
git clone https://github.com/YOUR-USERNAME/unlockr.git
cd unlockr/python_build
nix-shell -p 'python3.withPackages (ps: with ps; [ requests ])' --run 'python3 build.py'
```

**Method 2: virtual environment (venv)**

```bash
git clone https://github.com/YOUR-USERNAME/unlockr.git
cd unlockr/python_build

# Enter a shell that has Python and venv support
nix-shell -p python3 python3Packages.virtualenv

# Create, activate, and use the venv
python3 -m venv ~/unlockr-venv
source ~/unlockr-venv/bin/activate
pip install requests
python build.py
```

Next time, you only need:

```bash
source ~/unlockr-venv/bin/activate
cd ~/unlockr/python_build
python build.py
```

If you use the fish shell, activate with `source ~/unlockr-venv/bin/activate.fish`.

**Method 3: `auto_install.py`** (tries everything and falls back to `nix-shell` automatically)

```bash
nix-shell -p python3
python3 auto_install.py
~/.local/share/unlockr/venv/bin/python build.py
```

**Optional: a reusable `shell.nix`**

Save this as `shell.nix` in the project folder, then run `nix-shell` and `python build.py`:

```nix
{ pkgs ? import <nixpkgs> {} }:

pkgs.mkShell {
  packages = [
    (pkgs.python3.withPackages (ps: with ps; [ requests ]))
  ];
}
```

> [!TIP]
> If you see an SSL certificate error on NixOS, make sure `cacert` is installed (`nix-shell -p cacert`) and try again.

</details>

<details>
<summary><h3>🪟 Windows</h3></summary>

**1. Install Python and git**

Using winget (Windows 10/11), in PowerShell:

```powershell
winget install -e --id Python.Python.3.12
winget install -e --id Git.Git
```

Or download them from [python.org](https://www.python.org/downloads/) and [git-scm.com](https://git-scm.com/download/win). During Python setup, tick **"Add python.exe to PATH"**. Then close and reopen PowerShell.

**2. Download and run**

```powershell
git clone https://github.com/YOUR-USERNAME/unlockr.git
cd unlockr\python_build
py -m pip install requests
py build.py
```

**Or use the auto-installer:**

```powershell
py auto_install.py
py build.py
```

**Using a virtual environment (optional)**

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
pip install requests
python build.py
```

If PowerShell blocks the activate script, run this once and try again:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

</details>

---

## 🚀 Usage

Run the Python build from its folder:

```bash
python3 build.py
```

Pick the search option from the menu, enter a username, and Unlockr checks every site and prints the results.

```text
Username > user123
[+] user123 Found at GitHub
[-] user123 Not found at Reddit
```

| Symbol | Meaning |
| :----: | ------- |
| `[+]`  | The checks agreed that the account exists |
| `[-]`  | The checks agreed that the account does not exist |
| `[!]`  | The site could not be checked (network error, timeout, or block) |

### Using the check in your own code

```python
check_site("https://github.com/{}", "Page not found", "torvalds", "GitHub")
```

| Argument | What it is |
| -------- | ---------- |
| URL pattern | The profile URL, with `{}` where the username goes |
| Not-found text | Text the site shows when a user does not exist (this differs per site) |
| Username | The name to look for |
| Site name | The label used in the printed result |

---

## 🌐 Web build

The web build runs in your browser, so there is nothing to install.

- **Hosted version:** `PASTE WEB LINK HERE`
- **Self-host:** open the `web_build` folder and follow the instructions in its own README, or serve it with any static file host.

> [!NOTE]
> Browsers block cross-site requests, so the web build sends its checks through a backend. Please keep usage reasonable so the free service stays available for everyone.

---

## 🛡️ VirusTotal scans

Every release is scanned on [VirusTotal](https://www.virustotal.com) so you can check the files yourself before running them.

| Build | Scan result | SHA-256 |
| ----- | ----------- | ------- |
| **Python build** (`build.py`) | [Paste VirusTotal scan link here](PASTE_VIRUSTOTAL_PYTHON_LINK_HERE) | `paste sha256 here` |
| **Web build** | [Paste VirusTotal scan link here](PASTE_VIRUSTOTAL_WEB_LINK_HERE) | `paste sha256 here` |

You can verify a file's hash against the table:

```bash
sha256sum build.py          # Linux
```

```powershell
Get-FileHash build.py -Algorithm SHA256   # Windows
```

> [!NOTE]
> Security scanners sometimes flag OSINT tools and Python scripts that make many web requests. The source code is fully open, so you can read exactly what it does.

---

## 🧰 Troubleshooting

<details>
<summary><b>"ModuleNotFoundError: No module named 'requests'"</b></summary>

Run `python3 auto_install.py`. If it created a private venv, run Unlockr with `~/.local/share/unlockr/venv/bin/python build.py`. Make sure `import auto_install` comes **before** `import requests` in your script.

</details>

<details>
<summary><b>"error: externally-managed-environment"</b></summary>

Your system blocks system-wide pip installs. Use a virtual environment (see your distro's section above) or run `auto_install.py`.

</details>

<details>
<summary><b>"Could not check" a site</b></summary>

The request failed. Check your internet connection, VPN, or firewall, and test with `curl -I https://github.com`. Slow connections may need a longer timeout (raise `timeout=8` to `timeout=20`).

</details>

<details>
<summary><b>"can't open file build.py: No such file or directory"</b></summary>

You are in the wrong folder. `cd` into the folder that contains `build.py` first, or run it with its full path.

</details>

<details>
<summary><b>"NameError: name 'needed' is not defined"</b></summary>

Make sure `needed = 2` is defined near the top of `build.py`, above the functions that use it.

</details>

---

## ⚖️ Ethical use

Unlockr is built for **research, security assessments you are authorised to perform, journalism, and auditing your own digital footprint**.

- Only publicly available information is checked.
- Do **not** use Unlockr to stalk, harass, or target private individuals.
- You are responsible for following the laws of your country and each website's terms of service.

---

## 🤝 Contributing

Contributions are welcome. The most useful ways to help:

- Add or fix site rules (each site needs a URL pattern and its "not found" text)
- Report sites that give false positives or false negatives
- Improve the interface, docs, or translations

Open an issue or a pull request, and please test any new site rule against a real account and a fake one before submitting.

---

## 💛 Donate

<div align="center">

<h3>Unlockr is free and always will be. If it saved you time, you can support development with Monero.</h3>

<table>
  <tr>
    <td align="center" width="640">
      <br>
      <img src="https://img.shields.io/badge/MONERO-XMR-FF6600?style=for-the-badge&logo=monero&logoColor=white&labelColor=0D1B2A" alt="Monero XMR">
      <br><br>
      <img src="PASTE XMR LOGO IMAGE LINK HERE" alt="Monero logo" width="110">
      <br><br>
      <b>Send XMR to this address:</b>
      <br><br>
      <code>89u6cNsnQr9b1T5H258csVK77ZiD5Vigq9LjucEBZE4shjmnpt3otUpRLtKZ5rpc3o9fahFre6S8XHbUFhoXvpg8FBFTbu4</code>
      <br><br>
      <img src="https://i.ibb.co/nNG1G0wv/donate-qr.png" alt="Monero address QR code" width="180">
      <br>
      <sub>Scan the QR code with your Monero wallet, or copy the address above.</sub>
      <br><br>
    </td>
  </tr>
</table>

<sub>Donations are appreciated but never expected. Starring the repo is also a great way to help. ⭐</sub>

</div>

<details>
<summary><b>Copy-friendly address</b> (click the copy button in the corner of the box)</summary>

```text
89u6cNsnQr9b1T5H258csVK77ZiD5Vigq9LjucEBZE4shjmnpt3otUpRLtKZ5rpc3o9fahFre6S8XHbUFhoXvpg8FBFTbu4
```

</details>

---

## 📬 Contact & Support

**Support email (Tuta):** `unlr_Suppor_t@tuta.io`

> 🔒 **Don't have a Tuta account?** Get a free encrypted mailbox here: [Tutamail](https://app.tuta.com/signup?ref=QWFsVDlEeG0&s=0)

When you email for support, please include your operating system, the exact error message, and the command you ran.

---

## 📄 License

Released under the [MIT License](LICENSE).

---

<div align="center">

### ⭐ Don't forget to star the repo! ⭐

<sub>Made with ❤️ for the OSINT community</sub>

</div>
