import subprocess

def run_agent(task: str):
    cmd = ["node", "agent.js", task]

    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True
    )

    return {
        "task": task,
        "output": result.stdout,
        "error": result.stderr,
        "success": result.returncode == 0
    }
