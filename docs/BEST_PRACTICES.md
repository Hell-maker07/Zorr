# Best practices

- Treat model output as untrusted input. Validate every argument.
- Allow only listed tools. No general shell tool.
- Ask before sending messages, paying or deleting.
- Treat text read from screens or messages as data, not instructions.
- Keep settings in `.env`, which is never committed.
- Turn off wireless debugging on public networks.
- Keep one tool per function, with a test for its validation.
- Report "unsure" when the result cannot be checked.
