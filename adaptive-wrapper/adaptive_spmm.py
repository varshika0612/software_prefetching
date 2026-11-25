#!/usr/bin/env python3
"""Experimental adaptive wrapper for ASaP SpMM."""

import sys

from adaptive_wrapper import select_and_run


if __name__ == "__main__":
    raise SystemExit(select_and_run("spmm", sys.argv[1:]))
