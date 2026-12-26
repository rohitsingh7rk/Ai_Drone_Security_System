# AI Drone Security System — RohitAI edition

An educational Python and Streamlit dashboard for **simulated** drone observations and battery telemetry. It indexes descriptions in SQLite, applies rule-based alert logic, records vehicle-entry events, supports search, and offers a report and question-answering interface. No actual drone, camera feed, image recognition, drone commands, or verified identity tracking is included.

## Quick start on Windows

Requires Python 3.11 or 3.12 and internet access the first time dependencies are installed. Python 3.12 is recommended to match the environment used to test the core pipeline.

1. Extract the entire ZIP. Open the extracted folder containing app.py in VS Code.
2. Open the VS Code PowerShell terminal and run:

   ~~~powershell
   python --version
   .\setup.bat
   ~~~

   The setup script creates .venv, installs the dashboard dependencies, and creates .env from the template if it does not exist. No execution-policy change or virtual environment activation is needed.

3. Start the dashboard:

   ~~~powershell
   .\START_DRONE.bat
   ~~~

4. Open http://127.0.0.1:8501/ and click **Run Monitoring** in the sidebar. The offline demo uses predefined annotations for the supplied 34 fictional frames, no external AI model or API key. Explore the Overview, Security Alerts, Vehicle History, Frame Search and assistant tabs. Keep the terminal open; Ctrl+C stops the local server.

If you prefer manual commands:

~~~powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1
~~~

If port 8501 is occupied, use --server.port 8502 instead in the manual command.

## Modes and optional AI setup

By default DRONE_MODE=auto uses the offline simulation when no Gemini API key is configured. DRONE_MODE=demo explicitly prevents external AI calls even if keys are present. DRONE_MODE=live or auto with a configured Gemini key enables provider-based analysis of the **same synthetic text descriptions**, not actual drone video.

To use live provider integrations, install the optional packages:

~~~powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-live.txt
~~~

Edit the local .env file:

~~~dotenv
DRONE_MODE=live
GOOGLE_API_KEY=
MODEL_NAME=gemini-3.5-flash-lite
ANTHROPIC_API_KEY=
CLAUDE_MODEL=claude-haiku-4-5-20251001
ENABLE_CLAUDE_FALLBACK=false
CLAUDE_MAX_REQUESTS=10
~~~

Enter your own Gemini key from Google AI Studio (https://aistudio.google.com/). Optional Anthropic keys come from the Anthropic Console. The provider model names are the original project's configurable defaults; choose a structured-output-capable model available to your account. Neither the model IDs nor real API access have been verified in this environment. Do not publish your keys or add them to screenshots. Restart the dashboard after changing .env. Claude is disabled by default and may incur charges if enabled; the request counter is not a monetary spending limit.

Demo and live-provider results use separate local SQLite files. Successful analyses are reused when the source frame and analysis source match. The **Reanalyse all frames** checkbox bypasses the cache. Failed analyses are explicitly marked rather than invented as successful results. The last complete mission is replaced only once a new simulation has finished.

## Architecture

~~~text
Supplied simulated frames (descriptions + telemetry)
    |
    +-- Offline: predefined fixture annotations
    +-- Live: Gemini structured analysis (optional Claude fallback)
    |
    v
Rule-based alert logic + SQLite records
    |
    +-- Statistics / vehicle-entry history / indexed search
    +-- Offline database report or optional AI summary/questions
    |
    v
Streamlit dashboard
~~~

The system uses descriptive attributes in a fictional scenario, not verified unique identities. A person being present in a location is not evidence of criminal intent. Alert rules are educational examples and should not be used for real-world security decisions.

## Verified offline example results

The corrected core pipeline was run against the original 34-frame simulated scenario, using predefined demo annotations rather than an AI model.

| Metric | Result |
|---|---:|
| Total simulated frames | 34 |
| Fixture processing successes | 34 |
| Processing failures | 0 |
| Object observations | 26 |
| Vehicle entry events | 4 |
| Total alerts | 6 |
| Critical alerts | 1 |
| Final battery reading | 10% |

These are simulation results, not real-world object-detection accuracy or proof of model performance.

Example questions supported by the offline assistant:
- How many times did the blue truck enter?
- Were there any critical alerts?
- Where was smoke detected?
- What was the final battery reading?

Unsupported questions are identified as requiring an AI provider rather than answered with invented information.

## Tests

Run the offline regression suite (no provider calls):

~~~powershell
.\.venv\Scripts\python.exe -m unittest discover -v
~~~

For the same core pipeline from the terminal:

~~~powershell
$env:DRONE_MODE="demo"
.\.venv\Scripts\python.exe agent.py
~~~

In the Linux workspace, Python 3.12 compiled the source and all 14 core/mocked-provider tests passed. Streamlit was not available from the package index in that environment, so the interactive dashboard and native Windows scripts were not executed there. Actual Gemini/Claude requests were not made. The optional GitHub Actions workflow is configured to run the offline suite on a hosted runner after pushing the source; that workflow has not been run.
## Project Screenshots

![Screenshot 1](images/ph1.png)

![Screenshot 2](images/ph2.png)

![Screenshot 3](images/ph3.png)

![Screenshot 4](images/ph4.png)

![Screenshot 5](images/ph5.png)
## GitHub

Create a new repository and push the extracted source folder, not the original ZIP or .venv. The included .gitignore excludes the local environment, API keys, SQLite databases and cache files. Before making the repository public, ensure you have permission to publish the source. GitHub stores code; a Streamlit web app still needs a Python runtime to operate.

## Project files

- app.py — original Streamlit dashboard, updated modes and controls
- agent.py — monitoring pipeline, statistics, report and assistant
- simulator.py / demo_fixtures.py — simulated frames and predefined annotations
- detector.py / llm_provider.py — structured text analysis and optional provider fallback
- alert_engine.py — original rule-based alert logic
- database.py — transactional local SQLite storage and searches
- config.py / .env.example — configuration
- requirements.txt / requirements-live.txt — core and optional provider dependencies
- setup.bat / START_DRONE.bat — Windows setup and start
- test_api.py / test_fallback.py — offline and mocked regression tests

# Author
Rohit kumar

B.Tech, Electrical Engineering

Delhi Technological University
