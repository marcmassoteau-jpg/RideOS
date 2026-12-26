# Working agreement

Read README.md, STATUS.md and docs/backlog.md first. Pick the requested task or the next unblocked item. Preserve local edits. Keep changes reviewable. Keep instructions usable by a human without Codex.
- Separate simulated, compiled, bench-tested and road-tested claims. Never infer a physical test from CI. Use synthetic fixtures in Git. Keep locations, BLE identifiers, credentials and private rides out.
- Keep domain code standard C++17 with no Arduino, radio, graphics or filesystem dependency. Isolate all pin assignments in board adapters. Lock dependency versions after verifying builds. Keep offline checks working on macOS and Linux.
- Di2 scope is read-only observations and optional button events. No shift commands or configuration changes. Keep core functions usable without Di2.
- Check licenses and record upstream commit before importing external code, fonts or CAD. No license has been selected for distribution.
- Run python3 tests/check.py plus task tests. Include new host tests in CI. Update STATUS.md and affected docs in the same change. Never mark unrun tests passed.
