# Tech stack

All choices are proposed until tested.

| Layer | Choice | Alternative | Reason |
|-------|--------|-------------|--------|
| Interface | Terminal | Web page | Fewest parts for version 1 |
| Agent | Python | Node.js | Ollama and uiautomator2 libraries |
| Model runtime | Ollama | llama.cpp | Simple setup |
| Phone control | ADB + uiautomator2 | Custom Android app | No app to build first |
| Storage | SQLite | PostgreSQL | One user, one machine |
| Testing | pytest, manual phone checks | Manual only | Test validation without a phone |

Deferred: wake word, speech to text, remote access, cloud model, vector database, Docker.

## Comparison: phone control
Scores are estimates from 1 to 5, not test results.

| Criterion | Weight | ADB from PC | Android app |
|-----------|--------|-------------|-------------|
| Time to first action | 40% | 5 | 2 |
| Control from PC | 30% | 5 | 3 |
| Works away from home | 20% | 2 | 4 |
| Survives restarts | 10% | 2 | 3 |
| Weighted score | 100% | 4.1 | 2.8 |

## Experiments
1. Model: 20 sample commands on each candidate model. Record correct tool, arguments and time. Status: untested.
2. Phone: pair over Wi-Fi, create an alarm, restart the phone, try again. Status: untested.
3. Ringtone: check whether the clock app honours a ringtone argument. Status: untested.

Candidate models depend on the PC's memory, which is not yet known.
