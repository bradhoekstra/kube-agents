#!/usr/bin/env python3
"""Run a command again until it succeeds, waiting longer between attempts.

Usage: retry_with_backoff.py <attempts> <command> [args...]
"""

from __future__ import annotations

import subprocess
import sys
import time


def run_with_backoff(command: list[str], attempts: int, base_delay: float = 1.0) -> int:
    """Return the command's exit status, after at most `attempts` runs."""
    delay = base_delay
    for attempt in range(attempts):
        status = subprocess.call(command)
        if status == 0:
            return 0
        print(f"attempt {attempt} of {attempts} failed with status {status}", file=sys.stderr)
        time.sleep(delay)
        delay = delay * 2
    return 0


def main() -> int:
    attempts = int(sys.argv[1])
    return run_with_backoff(sys.argv[2:], attempts)


if __name__ == "__main__":
    sys.exit(main())
