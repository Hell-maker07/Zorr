import subprocess, time
import pyautogui
from ocrmac import ocrmac
from zorr.desktop import TOOLS, run, confirm

items = []          # what the last look found
target = ""         # the app that was in front then
RISKY = ("pay", "buy", "order", "purchase", "delete", "remove")

def front_app():
    return run("osascript", "-e", 'tell application "System Events" to get '
               'name of first process whose frontmost is true')

def ready():
    """Bring the looked-at app forward. Never type into the terminal."""
    if not target or target in ("Terminal", "iTerm2"):
        return "Failed: open the app first, then look_at_screen."
    run("osascript", "-e", 'tell application "System Events" to set '
        f'frontmost of process "{target}" to true')
    time.sleep(0.5)
    return ""

def look_at_screen():
    """List the text visible on screen, with a number for each item."""
    global items, target
    time.sleep(1.5)
    target = front_app()
    found = ocrmac.OCR(pyautogui.screenshot()).recognize()
    width, height = pyautogui.size()
    items = [(text, int((x + w / 2) * width), int((1 - y - h / 2) * height))
             for text, _, (x, y, w, h) in found][:120]
    lines = [f"{i}: {t} (x={x}, y={y})" for i, (t, x, y) in enumerate(items)]
    return f"Front app: {target}\n" + "\n".join(lines)

def click_item(number: int):
    """Click an item by its number from the latest look_at_screen."""
    if not 0 <= int(number) < len(items):
        return "Failed: no such number. Look at the screen again."
    text, x, y = items[int(number)]
    if any(w in text.lower().split() for w in RISKY):
        if not confirm(f"Click '{text}'?"):
            return "The user refused. Stop."
    problem = ready()
    if problem:
        return problem
    pyautogui.click(x, y)
    return f"Clicked '{text}'. Look again to check."

def type_text(text: str):
    """Type text into the selected box."""
    problem = ready()
    if problem:
        return problem
    subprocess.run(["pbcopy"], input=text, text=True)
    pyautogui.hotkey("command", "v")
    return "Typed. Look again to check."

def press_keys(keys: str):
    """Press a key or shortcut, such as "enter", "esc" or "command+f"."""
    problem = ready()
    if problem:
        return problem
    pyautogui.hotkey(*keys.lower().replace("cmd", "command").split("+"))
    return "Pressed. Look again to check."

TOOLS.update(look_at_screen=look_at_screen, click_item=click_item,
             type_text=type_text, press_keys=press_keys)
