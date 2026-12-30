from zorr.desktop import TOOLS, run

def approve(kind, code):
    """Show exactly what will run. Nothing runs without a 'y'."""
    shown = "".join(c if c.isprintable() or c == "\n" else repr(c)[1:-1]
                    for c in code)
    print(f"\n--- {kind} ---\n{shown}\n----------------")
    return input("Run this? [y/N] ").strip().lower() == "y"

def run_terminal(command: str):
    """Run a zsh command on the Mac, for tasks no other tool covers."""
    if not approve("Terminal command", command):
        return "The user refused. Do not retry it."
    return run("/bin/zsh", "-c", command)[:2000]

def run_applescript(script: str):
    """Run AppleScript to control Mac apps and system features."""
    if not approve("AppleScript", script):
        return "The user refused. Do not retry it."
    return run("osascript", "-e", script)[:2000]

TOOLS.update(run_terminal=run_terminal, run_applescript=run_applescript)
from zorr import screen
