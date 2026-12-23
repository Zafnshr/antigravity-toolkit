import subprocess
import json
import time

def send_request(process, method, params, id_num):
    request = {
        "jsonrpc": "2.0",
        "id": id_num,
        "method": method,
        "params": params
    }
    req_str = json.dumps(request) + "\n"
    process.stdin.write(req_str)
    process.stdin.flush()

def check_idea():
    process = subprocess.Popen(
        ["uvx", "idea-reality-mcp"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        encoding="utf-8",
        text=True
    )
    
    # Send initialize request
    send_request(process, "initialize", {"protocolVersion": "2024-11-05", "capabilities": {}, "clientInfo": {"name": "test-client", "version": "1.0.0"}}, 1)
    
    # Wait for response 1
    while True:
        line = process.stdout.readline()
        if not line: break
        try:
            resp = json.loads(line.strip())
            if resp.get('id') == 1:
                break
        except:
            pass
            
    # Send initialized notification
    process.stdin.write(json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized"}) + "\n")
    process.stdin.flush()
    
    # Send tool call
    send_request(process, "tools/call", {
        "name": "idea_check",
        "arguments": {
            "idea_text": "Medical studying platform that converts PDF slides into images and uses LLaMA vision models on Groq to analyze them, generating structured didactic medical notes and adaptive multiple-choice quizzes, while intelligently sourcing and inserting relevant textbook diagram images inline.",
            "depth": "deep"
        }
    }, 2)
    
    print("Waiting for idea check result...")
    try:
        while True:
            line = process.stdout.readline()
            if not line: break
            try:
                resp = json.loads(line.strip())
                if resp.get('id') == 2:
                    print("\n--- FINAL RESULT ---")
                    print(json.dumps(resp, indent=2))
                    break
            except:
                pass
    finally:
        process.terminate()

if __name__ == "__main__":
    check_idea()

