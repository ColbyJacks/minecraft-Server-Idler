from google import genai  # Use the new import
import time
import os
from mcrcon import MCRcon

# --- CONFIGURATION ---
RCON_PASS = os.getenv("MC_RCON_PASS", "1234")
LOG_PATH = os.getenv("MC_LOG_PATH", r"C:/Users/Colby/Desktop/minecraft Server Idler/logs/latest.log")

# Initialize the genai Client (retrieves GEMINI_API_KEY from environment)
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("Warning: GEMINI_API_KEY environment variable is not set. The Gemini client may fail to initialize.")

client = genai.Client(api_key=api_key)

def handle_ai_response(question):
    # New syntax for generating content
    response = client.models.generate_content(
        model="gemini-2.5-flash", # You can now use the latest 2.0 models!
        contents=f"You are a Minecraft server manager. Be brief. Question: {question}"
    )
    
    try:
        with MCRcon("127.0.0.1", RCON_PASS) as mcr:
            mcr.command(f"say AI Manager: {response.text}")
    except Exception as e:
        print(f"RCON Error: {e}")

def watch_logs():
    # Make sure the file exists first
    if not os.path.exists(LOG_PATH):
        print(f"Waiting for {LOG_PATH}...")
        while not os.path.exists(LOG_PATH): 
            time.sleep(2)

    with open(LOG_PATH, "r", encoding="utf-8", errors="ignore") as f:
        f.seek(0, os.SEEK_END)
        print("AI Manager is watching latest.log!")
        while True:
            line = f.readline()
            if "!manager" in line:
                question = line.split("!manager")[-1].strip()
                handle_ai_response(question)
            time.sleep(0.1)

if __name__ == "__main__":
    watch_logs()
