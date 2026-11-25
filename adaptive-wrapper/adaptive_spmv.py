#!/usr/bin/env python3
"""Choose an SpMV prefetch distance from matrix statistics and cache fit."""

import sys

from adaptive_wrapper import select_and_run


if __name__ == "__main__":
    raise SystemExit(select_and_run("spmv", sys.argv[1:]))
