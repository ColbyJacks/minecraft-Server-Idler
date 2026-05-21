# Minecraft Server Idler & AI Manager 🎮🤖

A lightweight Python suite designed to run Minecraft servers efficiently by automatically waking them up on player connections, shutting them down during periods of inactivity, and integrating a Gemini-powered AI server assistant.

---

## Features

### 🔌 1. Auto Start & Graceful Idle Stop (`serverAutoStartAndStop.py`)
* **Zero-Player Sleep Mode:** Listens on the default Minecraft port (`25565`) while the server is sleeping.
* **On-Demand Wake Up:** When a player attempts to join the server, the socket listener detects the incoming connection, closes the temporary port socket, and automatically boots the Minecraft server.
* **Smart Idle Tracking:** Regularly queries the player count using RCON. If the player count is `0` for longer than the configured limit (e.g. `20` seconds), it safely sends a `/stop` command via RCON and returns to sleeping state.
* **Resource Optimization:** Significantly cuts down on idle server memory and CPU consumption.

### 🧠 2. Gemini AI RCON Server Assistant (`aiRCON.py`)
* **Live Chat Watching:** Scans the Minecraft server's `latest.log` file in real-time.
* **Gemini integration:** Listens for the `!manager <your question>` trigger in-game.
* **Automated Broadcasting:** Resolves answers through the modern Gemini AI API (`gemini-2.5-flash`) and uses RCON to broadcast the AI response directly into the server's in-game chat using `/say`.

---

## Getting Started

### Prerequisites
* Python 3.8+
* Java installed on the system (and configured in PATH)
* A Minecraft server jar file configured with RCON enabled.

Ensure RCON is enabled in your server's `server.properties`:
```properties
enable-rcon=true
rcon.port=25575
rcon.password=1234
```

### Installation

1. Clone this repository:
   ```bash
   git clone <repository-url>
   cd minecraft-Server-Idler
   ```

2. Install python dependencies:
   ```bash
   pip install mcrcon google-genai
   ```

---

## Configuration & Usage

The scripts can be configured by setting environment variables or using the fallback defaults inside the source files:

### 1. Environment Variables
* `GEMINI_API_KEY`: Required for the AI Manager. Obtain one from Google AI Studio.
* `MC_RCON_PASS`: Your server RCON password (default: `1234`).
* `MC_LOG_PATH`: Absolute path to your server's `latest.log` (default: `C:/Users/Colby/Desktop/minecraft Server Idler/logs/latest.log`).
* `MC_JAR_NAME`: File name of your server jar (default: `server.jar`).
* `MC_IDLE_TIME_LIMIT`: Idle duration limit in seconds before the server stops (default: `20`).

### 2. Launching the Auto-Start/Idler
Run the listener script. It will sleep and listen for connections on port `25565`:
```bash
python serverAutoStartAndStop.py
```

### 3. Launching the AI Chat Assistant
Set your Gemini API Key and run the assistant script to watch your chat logs:
```bash
# Windows PowerShell
$env:GEMINI_API_KEY="your-gemini-api-key"
python aiRCON.py

# Windows Command Prompt
set GEMINI_API_KEY="your-gemini-api-key"
python aiRCON.py
```

---

## Security Warning ⚠️
> [!WARNING]
> Never commit your raw Gemini API keys or sensitive passwords to public version control! Always use environment variables or a `.env` file (which is included in `.gitignore` by default).

---

## License
This project is open-source and free to use.
