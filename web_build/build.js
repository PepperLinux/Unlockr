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
  const res = await fetch("LINK HERE");
  if (!res.ok) {
    throw new Error(`HTTP ${res.status}`);
  }
  const code = await res.text();
  return await pyodide.runPythonAsync(code);
}

runGitHubPython().catch(console.error);