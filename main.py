#!/usr/bin/env python3
"""Write the One-Shot TypeScript Prompt Formula to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only. The entry is the formula itself: the text a developer pastes to
an AI coding agent to ship a clean, zero-bug TypeScript app in one shot.
"""

import os
import sys

ENTRY = (
    "You are a senior TypeScript engineer. Build [APP: one-line purpose] with "
    "[STACK: runtime, framework, UI lib]. One pass, complete and working. "
    "Rules: strict mode on; every value typed; no any, no @ts-ignore, no "
    "@ts-expect-error, no non-null assertion, no unsafe casts. Dependencies: use only [DEPS: "
    "list or 'none'], pin versions, add nothing new without a stated reason. "
    "Handle every error explicitly: Result types or try/catch at each "
    "boundary, never a silent catch, never an unhandled rejection. No dead "
    "code, no TODOs, no placeholder logic. Unclear detail: pick the "
    "reasonable option, note it, never stall. Tests: [TESTS: framework] "
    "covering every public function and edge case, all passing. Verify: run "
    "npm run build, npm test, npm run lint until all three exit 0, smoke-test "
    "the main flow, then paste each command with its output "
    "and the files changed. Ship only when all three are green and the smoke "
    "test passes. If a check fails, fix the cause, never weaken the check."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
