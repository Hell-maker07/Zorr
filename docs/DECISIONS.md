# Decisions

Owner: Saubhagya. Date: 30 December 2026. All are proposed.

## D01 Local model first
- Alternative: cloud API.
- Reason: no per-token bill, commands stay local.
- Cost: weaker and slower, depending on hardware.
- Review: accuracy stays below 9 of 10.

## D02 PC is the brain
- Alternative: run the agent on the phone.
- Reason: more memory and easier debugging.
- Cost: phone commands need the PC on and reachable.
- Review: regular need to use it away from the PC.

## D03 Text before voice
- Alternative: wake word first.
- Reason: test actions before adding audio errors.
- Cost: not hands-free yet.
- Review: version 1 demo passes.
