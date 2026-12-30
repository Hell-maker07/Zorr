# Requirements

## People
One user, the owner of the PC and phone.

## Functional (version 1)
| ID | Success case | Failure case |
|----|--------------|--------------|
| F01 Set alarm | "alarm at 7:00" creates a 07:00 alarm on the phone | Invalid time: ask again, create nothing |
| F02 Open phone app | A known app name opens that app | Unknown app: say so, open nothing |
| F03 Open PC folder | A known folder opens | Missing folder: show an error |
| F04 Report result | Every command ends with done, failed or unsure | Never claim success without a check |
| F05 Phone offline | PC tools still work | Phone commands explain how to reconnect |

## Quality targets (proposed, not measured)
| Quality | Target | Check |
|---------|--------|-------|
| Accuracy | Right tool and arguments in 9 of 10 trials | Run each command 10 times |
| Speed | Action starts within 10 seconds | Time 20 commands |
| Privacy | Version 1 sends no command to a cloud service | Run with internet off |
| Safety | No unlisted tool can run | Ask for an unsupported action |
| Cost | No paid API in version 1 | Review dependencies |

## Normal journey
Type "set an alarm for 7" -> model picks `set_alarm` -> input is validated -> phone creates it -> user sees the result.

## Recovery paths
1. Phone not connected: report it, do not retry forever.
2. Model picks no tool or an unknown tool: ask the user to rephrase.
3. Reply lost after the action ran: check the phone before repeating.
