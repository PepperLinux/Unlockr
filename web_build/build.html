<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Advanced Pyodide GitHub Runner</title>
    <!-- Load Pyodide from CDN -->
    <script src="https://cdn.jsdelivr.net/pyodide/v0.25.0/full/pyodide.js"></script>
    <style>
        body { font-family: monospace; background: #1e1e1e; color: #d4d4d4; padding: 20px; }
        #console { background: #000; color: #4af626; padding: 15px; border-radius: 5px; height: 300px; overflow-y: auto; white-space: pre-wrap; }
        button { padding: 10px 20px; background: #007acc; color: white; border: none; cursor: pointer; border-radius: 4px; font-weight: bold; }
        button:disabled { background: #555; cursor: not-allowed; }
    </style>
</head>
<body>

    <h2>Pyodide WebAssembly Remote Execution Engine</h2>
    <p>Target GitHub Raw URL: <input type="text" id="githubUrl" style="width: 400px;" value="https://raw.githubusercontent.com/PepperLinux/Unlockr/refs/heads/main/python_build/build.py"></p>
    <button id="runBtn" onclick="executeRemotePython()">Execute Python Code</button>
    
    <h3>Execution Console Output:</h3>
    <div id="console">Initializing Pyodide environment...</div>

    <script>
        let pyodideInstance = null;
        const consoleDiv = document.getElementById('console');
        const runBtn = document.getElementById('runBtn');

        function logToConsole(text, isError = false) {
            consoleDiv.style.color = isError ? '#ff6b6b' : '#4af626';
            consoleDiv.textContent += text + "\n";
            consoleDiv.scrollTop = consoleDiv.scrollHeight;
        }

        async function initPyodide() {
            try {
                logToConsole("Loading Pyodide WebAssembly runtime...");
                pyodideInstance = await loadPyodide();
                
                logToConsole("Installing package manager (micropip)...");
                await pyodideInstance.loadPackage("micropip");
                const micropip = pyodideInstance.pyimport("micropip");
                
                logToConsole("Installing requests module (bridged to browser fetch)...");
                await micropip.install("requests");
                
                logToConsole("Pyodide environment fully initialized and ready.");
                runBtn.disabled = false;
            } catch (err) {
                logToConsole("Initialization failed: " + err.message, true);
            }
        }

        async function executeRemotePython() {
            if (!pyodideInstance) {
                alert("Pyodide is still initializing.");
                return;
            }

            const url = document.getElementById('githubUrl').value;
            logToConsole(`\n[FETCH] Requesting raw script from: ${url}`);

            try {

                const response = await fetch(url);
                if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);
                const pythonCode = await response.text();

                logToConsole("[EXEC] Running code in browser Wasm sandbox...");

      
                pyodideInstance.runPython(`
                    import sys
                    import io
                    sys.stdout = io.StringIO()
                    sys.stderr = io.StringIO()
                `);


                await pyodideInstance.runPythonAsync(pythonCode);


                const stdout = pyodideInstance.runPython("sys.stdout.getvalue()");
                const stderr = pyodideInstance.runPython("sys.stderr.getvalue()");

                if (stdout) logToConsole(stdout);
                if (stderr) logToConsole(stderr, true);
                logToConsole("[COMPLETE] Execution finished successfully.");

            } catch (err) {
                logToConsole("[ERROR] " + err.message, true);
            }
        }


        initPyodide();
    </script>
</body>
</html>
