// !! NON TESTED BUILD COULD ERROR HARD !!
async function runGitHubPython() {
  const pyodide = await loadPyodide({
    indexURL: "https://cdn.jsdelivr.net/pyodide/v0.27.0/full/"
  });
  await pyodide.loadPackage("micropip");
  const micropip = pyodide.pyimport("micropip");
  await micropip.install("pyodide-http");
  await pyodide.runPythonAsync(`
import pyodide_http
pyodide_http.patch_all()
`);
  const res = await fetch("https://raw.githubusercontent.com/PepperLinux/Unlockr/refs/heads/main/python_build/build.py");
  if (!res.ok) {
    throw new Error(`HTTP ${res.status}`);
  }
  const code = await res.text();
  return await pyodide.runPythonAsync(code);
}

runGitHubPython().catch(console.error);
