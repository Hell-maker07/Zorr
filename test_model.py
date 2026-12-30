import time, ollama

# These only describe the tools. Nothing is executed.
def set_alarm(hour: int, minute: int):
    """Set an alarm on the phone (24-hour time)."""

def open_phone_app(name: str):
    """Open an app on the phone."""

def open_mac_folder(name: str):
    """Open a folder on the Mac."""

tests = [
    "set an alarm for 7 am",
    "wake me at quarter to nine tonight",
    "open YouTube on my phone",
    "open my downloads folder",
    "what is 2 plus 2",  # should call no tool
]

for text in tests:
    start = time.time()
    res = ollama.chat(
        model="qwen3.5:9b",
        messages=[{"role": "user", "content": text}],
        tools=[set_alarm, open_phone_app, open_mac_folder],
        think=False,  # skip long reasoning, for faster replies
    )
    calls = [(c.function.name, c.function.arguments)
             for c in res.message.tool_calls or []]
    print(f"{text!r} -> {calls} ({time.time() - start:.1f}s)")
