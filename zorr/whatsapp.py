import json, time, urllib.parse
from pathlib import Path
from zorr.desktop import TOOLS, run

CONTACTS = Path(__file__).parent.parent / "contacts.json"
last_sent = {}

PRESS_ENTER = """tell application "WhatsApp" to activate
delay 1
tell application "System Events"
  set front to name of first application process whose frontmost is true
  if front does not contain "WhatsApp" then error "WhatsApp is not in front"
  key code 36
end tell"""

def send_whatsapp(contact: str, message: str, user_text: str = ""):
    """Send a WhatsApp message to a saved contact."""
    book = {k.lower(): v for k, v in json.loads(CONTACTS.read_text()).items()}
    name, said = contact.strip().lower(), user_text.lower()
    if name not in book:
        return f"Not sent: '{contact}' is not in contacts.json."
    if name not in said or message.lower() not in said:
        return "Not sent: name or message differs from what the user typed."
    if time.time() - last_sent.get((name, message), 0) < 30:
        return "Not sent again: this was just attempted."
    url = (f"whatsapp://send?phone={book[name]}"
           f"&text={urllib.parse.quote(message)}")
    out = run("open", url)
    if out.startswith("Failed"):
        return out
    time.sleep(3)
    out = run("osascript", "-e", PRESS_ENTER)
    if out.startswith("Failed"):
        return out
    last_sent[(name, message)] = time.time()
    return "Enter pressed in WhatsApp. Delivery not verified. Do not retry."

TOOLS["send_whatsapp"] = send_whatsapp
