import ollama

def set_alarm(hour: int, minute: int):
    """Set an alarm on the phone (24-hour time)."""

RULES = ("Convert times to 24-hour format. 'Quarter to X' means 45 minutes "
         "past the hour before X. Example: quarter to six in the evening is 17:45.")

tests = {
    "wake me at quarter to nine tonight": (20, 45),
    "alarm at quarter past seven in the morning": (7, 15),
    "set an alarm for half past ten at night": (22, 30),
    "wake me at ten to six tomorrow morning": (5, 50),
}

for text, want in tests.items():
    right = 0
    for _ in range(5):
        res = ollama.chat(model="qwen3.5:9b", think=False, tools=[set_alarm],
                          messages=[{"role": "system", "content": RULES},
                                    {"role": "user", "content": text}])
        calls = res.message.tool_calls or []
        args = calls[0].function.arguments if calls else {}
        got = (args.get("hour"), args.get("minute"))
        right += got == want
    print(f"{text!r}: {right}/5, last answer {got}")
