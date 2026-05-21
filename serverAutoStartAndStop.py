import socket
import subprocess
import time
import os
from mcrcon import MCRcon

# --- CONFIGURATION ---
JAR_NAME = os.getenv("MC_JAR_NAME", "server.jar")  # Your server file name
RCON_PASS = os.getenv("MC_RCON_PASS", "1234")
RCON_PORT = int(os.getenv("MC_RCON_PORT", 25575))
MC_PORT = int(os.getenv("MC_PORT", 25565))
IDLE_TIME_LIMIT = int(os.getenv("MC_IDLE_TIME_LIMIT", 20))  # idle limit in seconds


def start_mc_server():
    # Starts the server in a new window
    print("Player detected! Launching Minecraft...")
    process = subprocess.Popen(["java", "-Xmx6G", "-Xms2G", "-jar", JAR_NAME, "nogui"], 
                                creationflags=subprocess.CREATE_NEW_CONSOLE)
    return process

def get_player_count():
    try:
        with MCRcon("127.0.0.1", RCON_PASS, port=RCON_PORT) as mcr:
            resp = mcr.command("list")
            # Typical response: "There are 0 of 20 players online"
            parts = resp.split(" ")
            return int(parts[2])
    except:
        return -1 # Server might still be starting up

def run_manager():
    while True:
        # STEP 1: Listen for a connection (Wake-up mode)
        print(f"Server Sleeping... Listening on port {MC_PORT}")
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind(("0.0.0.0", MC_PORT))
            s.listen(1)
            conn, addr = s.accept()
            conn.close() # Close connection so MC can take the port
        
        # STEP 2: Start the server
        mc_process = start_mc_server()
        
        # STEP 3: Monitor for idleness
        print("Server is up. Monitoring player activity...")
        empty_start_time = None
        
        while True:
            time.sleep(30) # Check every 30 seconds
            count = get_player_count()
            
            if count == 0:
                if empty_start_time is None:
                    empty_start_time = time.time()
                
                elapsed = time.time() - empty_start_time
                print(f"Server empty for {int(elapsed)}s...")
                
                if elapsed >= IDLE_TIME_LIMIT:
                    print("Idle limit reached. Shutting down...")
                    try:
                        with MCRcon("127.0.0.1", RCON_PASS, port=RCON_PORT) as mcr:
                            mcr.command("stop")
                    except:
                        mc_process.kill() # Force kill if RCON fails
                    
                    mc_process.wait() # Wait for process to fully end
                    break # Go back to Step 1 (Listening)
            else:
                empty_start_time = None # Reset timer if someone is online

if __name__ == "__main__":
    run_manager()
