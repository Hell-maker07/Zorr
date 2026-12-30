# Architecture

```
typed command -> agent (Python, PC) -> Ollama model: which tool?
                      |
                      +-> PC tools
                      +-> phone tools (ADB over Wi-Fi)
                      +-> SQLite action log
```

## One request
1. Agent sends the text and tool list to the model.
2. Agent checks the tool name against an allow-list and validates arguments.
3. Risky actions need the user's confirmation.
4. Tool runs on the PC or phone.
5. Agent records the result and shows it.

The model only suggests an action. The agent code decides whether it runs.

## Data model (proposed)
| Table | Fields | Rule |
|-------|--------|------|
| commands | id (PK), text, created_at | Text is required |
| actions | id (PK), command_id (FK), tool, arguments, status, finished_at (optional) | status: pending, done, failed, unsure |

- Deleting a command deletes its actions.
- The database stays local and is not committed.
- An action is saved as pending before it runs, then updated.
