import subprocess, urllib.parse
from pathlib import Path
from zorr.timeparse import parse_time

HOME = Path.home()

def run(*cmd):
    """Run one fixed program. No shell, so text can't become commands."""
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        return "Failed: " + r.stderr.strip()
    return r.stdout.strip() or "Done"

def confirm(question):
    return input(question + " [y/N] ").strip().lower() == "y"

def open_app(name: str):
    """Open an application on the Mac."""
    return run("open", "-a", name)

def open_folder(name: str):
    """Open a folder in the home directory, such as Downloads."""
    path = (HOME / name).resolve()
    if not path.is_relative_to(HOME) or not path.is_dir():
        return f"Failed: no folder called {name}"
    return run("open", str(path))

def find_files(query: str):
    """Find files on the Mac by part of their name."""
    out = run("mdfind", "-onlyin", str(HOME), "-name", query)
    if out == "Done":
        return "No files found"
    return "\n".join(out.splitlines()[:10])

def web_search(query: str):
    """Search the web in the browser."""
    return run("open", "https://www.google.com/search?q="
               + urllib.parse.quote_plus(query))

def open_website(url: str):
    """Open a website address in the browser."""
    if "://" not in url:
        url = "https://" + url
    if not url.startswith(("http://", "https://")):
        return "Failed: only web addresses are allowed"
    return run("open", url)

def set_volume(percent: int):
    """Set the Mac's output volume from 0 to 100."""
    level = max(0, min(100, int(percent)))
    return run("osascript", "-e", f"set volume output volume {level}")

REMINDER = """on run argv
  set d to current date
  set hours of d to (item 2 of argv) as integer
  set minutes of d to (item 3 of argv) as integer
  set seconds of d to 0
  if (item 4 of argv) is "tomorrow" or d < (current date) then set d to d + 1 * days
  tell application "Reminders" to make new reminder with properties {name:item 1 of argv, remind me date:d}
  return "Reminder set for " & (d as string)
end run"""

def set_reminder(title: str, user_text: str):
    """Create a reminder or alarm at a time of day."""
    when = parse_time(user_text)
    if when is None:
        return "I need a clear time, for example: at 7:30 pm"
    day = "tomorrow" if "tomorrow" in user_text.lower() else "next"
    if not confirm(f"Remind '{title}' at {when[0]:02}:{when[1]:02} ({day})?"):
        return "Cancelled"
    return run("osascript", "-e", REMINDER, title,
               str(when[0]), str(when[1]), day)

def list_shortcuts():
    """List the Apple Shortcuts that can be run."""
    return run("shortcuts", "list")

def run_shortcut(name: str):
    """Run one of the user's Apple Shortcuts by its exact name."""
    if not confirm(f"Run shortcut '{name}'?"):
        return "Cancelled"
    return run("shortcuts", "run", name)

TOOLS = {f.__name__: f for f in (
    open_app, open_folder, find_files, web_search, open_website,
    set_volume, set_reminder, list_shortcuts, run_shortcut)}
