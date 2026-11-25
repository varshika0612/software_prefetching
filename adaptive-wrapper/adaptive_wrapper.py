"""Shared matrix inspection, cache-budget, and distance-selection helpers."""

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Optional, Sequence, Tuple

import numpy as np

ASAP_DIR = Path(
    os.environ.get(
        "ASAP_ROOT",
        Path(__file__).resolve().parents[1] / "asap",
    )
).expanduser().resolve()
if not (ASAP_DIR / "input_manager.py").is_file():
    raise RuntimeError(
        f"ASaP checkout not found at {ASAP_DIR}; set ASAP_ROOT to its directory"
    )
if str(ASAP_DIR) not in sys.path:
    sys.path.insert(0, str(ASAP_DIR))

from input_manager import InputManager


DEFAULT_CONFIG = Path(__file__).resolve().with_name("adaptive_prefetch_config.json")

# Midpoints between the observed avg-nnz/row samples in ss_bench_1104.log:
# (6.46, 14.00) and (22.00, 26.10). Distances are the medians of the
# measured best distances in each resulting bucket (with the nearest
# measured distance used when the median falls between sweep candidates).
SPMV_DISTANCE_BINS = (
    (10.23, 16),
    (24.05, 45),
    (float("inf"), 64),
)


def select_spmv_distance(avg_nnz_per_row: float) -> int:
    if avg_nnz_per_row < 0:
        raise ValueError("average nnz per row cannot be negative")
    for upper_bound, distance in SPMV_DISTANCE_BINS:
        if avg_nnz_per_row <= upper_bound:
            return distance
    raise AssertionError("distance bins must cover all nonnegative values")


def select_spmm_distance(avg_nnz_per_row: float, dense_width: int) -> int:
    """Return a provisional SpMM distance for an explicit cross-kernel test.

    Checkpoint 1 contains no SpMM distance sweep. This separate entry point
    deliberately labels the SpMV-derived choice as experimental so it can be
    replaced when SpMM-specific measurements are available.
    """
    if dense_width <= 0:
        raise ValueError("dense width must be positive")
    return select_spmv_distance(avg_nnz_per_row)


def parse_driver_args(
    argv: Sequence[str], kernel: str
) -> Tuple[argparse.Namespace, list]:
    parser = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
    parser.add_argument("--matrix-format", choices=("csr", "csc", "coo"), default="csr")
    parser.add_argument("-i", type=int, default=1024)
    parser.add_argument("-j", type=int, default=1024)
    parser.add_argument("-d", "--density", type=float, default=0.05)
    parser.add_argument("--dtype", default="float64")
    if kernel == "spmm":
        parser.add_argument("-k", default="cache-line")
    parser.add_argument("action", choices=("benchmark",))
    parser.add_argument("in_source", choices=("synthetic", "SuiteSparse"))
    parser.add_argument("name", nargs="?")
    input_options = {
        "--matrix-format",
        "-i",
        "-j",
        "-d",
        "--density",
        "--dtype",
    }
    if kernel == "spmm":
        input_options.add("-k")
    short_input_options = ("-i", "-j", "-d") + (("-k",) if kernel == "spmm" else ())
    positional_tokens = {"benchmark", "synthetic", "SuiteSparse"}
    filtered = []
    tokens = list(argv)
    index = 0
    while index < len(tokens):
        token = tokens[index]
        attached_short = next(
            (option for option in short_input_options if token.startswith(option) and token != option),
            None,
        )
        if attached_short is not None and token != attached_short:
            filtered.extend((attached_short, token[len(attached_short) :]))
            index += 1
            continue
        if token in input_options:
            filtered.append(token)
            if index + 1 >= len(tokens):
                raise ValueError(f"missing value for input option {token}")
            filtered.append(tokens[index + 1])
            index += 2
            continue
        if any(token.startswith(option + "=") for option in input_options):
            filtered.append(token)
            index += 1
            continue
        if token.startswith("-"):
            if "=" not in token and index + 1 < len(tokens):
                next_token = tokens[index + 1]
                if not next_token.startswith("-") and next_token not in positional_tokens:
                    index += 2
                    continue
            index += 1
            continue
        filtered.append(token)
        index += 1

    args = parser.parse_args(filtered)
    if args.in_source == "SuiteSparse" and not args.name:
        parser.error("SuiteSparse input requires a matrix name")
    if args.in_source == "synthetic" and args.name:
        parser.error("synthetic input does not accept a matrix name")
    return args, []


def _strip_wrapper_options(argv: Sequence[str], wrapper_options: set) -> list:
    cleaned = []
    skip_value = False
    for item in argv:
        if skip_value:
            skip_value = False
            continue
        if item in wrapper_options:
            skip_value = True
            continue
        if any(item.startswith(option + "=") for option in wrapper_options):
            continue
        cleaned.append(item)
    if skip_value:
        raise ValueError("missing value for adaptive-wrapper option")
    return cleaned


def _strip_driver_mode(argv: Sequence[str]) -> list:
    options = {"-o", "--optimization", "-pd", "--prefetch-distance"}
    cleaned = _strip_wrapper_options(argv, options)
    return [
        item
        for item in cleaned
        if not (item.startswith("-o") and item != "-o")
        and not (item.startswith("-pd") and item != "-pd")
    ]


def _load_config(path: Optional[str]) -> dict:
    config_path = Path(path).expanduser() if path else DEFAULT_CONFIG
    if not config_path.is_absolute():
        config_path = Path.cwd() / config_path
    try:
        with config_path.open(encoding="utf-8") as config_file:
            config = json.load(config_file)
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError(f"cannot read adaptive config {config_path}: {error}") from error
    if not isinstance(config, dict):
        raise ValueError(f"adaptive config must be a JSON object: {config_path}")
    return config


def _parse_cache_size(value: str) -> int:
    match = re.fullmatch(r"\s*(\d+)\s*([KMG]?)\s*", value, re.IGNORECASE)
    if not match:
        raise ValueError(f"unrecognized Linux cache size: {value!r}")
    multiplier = {"": 1, "K": 1024, "M": 1024**2, "G": 1024**3}
    return int(match.group(1)) * multiplier[match.group(2).upper()]


def detect_l2_cache_bytes() -> int:
    if not hasattr(os, "sched_getaffinity"):
        raise RuntimeError("automatic cache detection requires Linux CPU affinity support")
    cpus = sorted(os.sched_getaffinity(0))
    for cpu in cpus:
        cache_root = Path(f"/sys/devices/system/cpu/cpu{cpu}/cache")
        if not cache_root.is_dir():
            continue
        for index in sorted(cache_root.glob("index*")):
            try:
                level = (index / "level").read_text(encoding="ascii").strip()
                kind = (index / "type").read_text(encoding="ascii").strip()
                size = (index / "size").read_text(encoding="ascii").strip()
            except OSError:
                continue
            if level == "2" and kind in ("Unified", "Data"):
                return _parse_cache_size(size)
    raise RuntimeError("could not detect an L2 cache for the current CPU affinity")


def resolve_cache_budget(
    config: dict, override_bytes: Optional[int] = None
) -> Tuple[int, str]:
    if override_bytes is not None:
        if override_bytes <= 0:
            raise ValueError("cache budget must be positive")
        return override_bytes, "command-line override"

    configured_bytes = config.get("cache_budget_bytes")
    if configured_bytes is not None:
        if type(configured_bytes) is not int or configured_bytes <= 0:
            raise ValueError("cache_budget_bytes must be a positive integer or null")
        return configured_bytes, "configuration"

    fraction = config.get("cache_budget_fraction", 0.5)
    if not isinstance(fraction, (int, float)) or not 0 < fraction <= 1:
        raise ValueError("cache_budget_fraction must be in (0, 1]")
    l2_bytes = detect_l2_cache_bytes()
    budget = int(l2_bytes * fraction)
    if budget <= 0:
        raise ValueError("configured cache fraction yields an empty budget")
    return budget, f"{fraction:g} of detected L2 ({l2_bytes} bytes)"


def should_skip_prefetch(operand_bytes: int, cache_budget_bytes: int) -> bool:
    if operand_bytes < 0:
        raise ValueError("dense operand size cannot be negative")
    if cache_budget_bytes <= 0:
        raise ValueError("cache budget must be positive")
    return operand_bytes <= cache_budget_bytes


def load_matrix(args: argparse.Namespace):
    manager_args = argparse.Namespace(
        in_source=args.in_source,
        i=args.i,
        j=args.j,
        density=args.density,
        dtype=args.dtype,
        matrix_format=args.matrix_format,
        name=getattr(args, "name", None),
    )
    manager = InputManager(manager_args)
    matrix = manager.create_sparse_mat()
    return matrix, manager_args


def remove_adaptive_options(argv: Sequence[str]) -> list:
    return _strip_wrapper_options(
        argv,
        {"--cache-budget-bytes", "--adaptive-config"},
    )


def invoke_driver(
    kernel: str,
    argv: Sequence[str],
    use_prefetch: bool,
    distance: Optional[int],
) -> int:
    cleaned = _strip_driver_mode(remove_adaptive_options(argv))
    try:
        benchmark_position = cleaned.index("benchmark")
    except ValueError as error:
        raise ValueError("adaptive wrappers support the benchmark action only") from error

    if use_prefetch:
        mode = ["-o", "pref-mlir", "-pd", str(distance)]
    else:
        mode = ["-o", "no-opt"]
    driver_args = cleaned[:benchmark_position] + mode + cleaned[benchmark_position:]
    driver_path = ASAP_DIR / f"{kernel}.py"
    command = [sys.executable, str(driver_path), *driver_args]
    print(f"ASaP invocation argv: {json.dumps(command)}", flush=True)
    os.execvpe(sys.executable, command, os.environ)
    return 0


def matrix_average_nnz(matrix) -> float:
    rows = int(matrix.shape[0])
    if rows <= 0:
        raise ValueError("matrix must have at least one row")
    return float(matrix.nnz) / rows


def select_and_run(kernel: str, argv: Sequence[str]) -> int:
    parsed, _ = parse_driver_args(argv, kernel)
    wrapper_parser = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
    wrapper_parser.add_argument("--cache-budget-bytes", type=int)
    wrapper_parser.add_argument("--adaptive-config")
    wrapper_args, _ = wrapper_parser.parse_known_args(list(argv))

    matrix, manager_args = load_matrix(parsed)
    rows, columns = map(int, matrix.shape)
    nnz = int(matrix.nnz)
    avg_nnz = matrix_average_nnz(matrix)
    config = _load_config(wrapper_args.adaptive_config)
    budget, budget_source = resolve_cache_budget(config, wrapper_args.cache_budget_bytes)

    if kernel == "spmv":
        dtype = np.dtype(manager_args.dtype)
        dense_width = 1
        operand_bytes = columns * dtype.itemsize
        rule_description = "Checkpoint 1 SpMV distance rule"
    else:
        dtype = np.dtype(manager_args.dtype)
        dense_width = parsed.k
        if dense_width == "cache-line":
            dense_width = max(1, 64 // dtype.itemsize)
        else:
            dense_width = int(dense_width)
        if dense_width <= 0:
            raise ValueError("SpMM dense width must be positive")
        operand_bytes = columns * dense_width * dtype.itemsize
        rule_description = "experimental SpMV-derived rule; no SpMM calibration data"

    fits = should_skip_prefetch(operand_bytes, budget)
    prefetch = not fits
    if fits:
        distance = None
        reason = (
            f"dense operand ({operand_bytes} bytes) fits in the cache budget "
            f"({budget} bytes); software prefetching disabled"
        )
    else:
        distance = (
            select_spmv_distance(avg_nnz)
            if kernel == "spmv"
            else select_spmm_distance(avg_nnz, dense_width)
        )
        reason = (
            f"dense operand ({operand_bytes} bytes) exceeds the cache budget "
            f"({budget} bytes); selected distance {distance} using {rule_description}"
        )
    print(
        f"Adaptive {kernel.upper()}: rows={rows}, cols={columns}, nnz={nnz}, "
        f"avg_nnz_per_row={avg_nnz:.4f}, dense_width={dense_width}"
    )
    print(f"Dense vector size: {operand_bytes} bytes (dtype={dtype.name})")
    print(f"Cache budget: {budget} bytes ({budget_source})")
    print(f"Decision: {reason}", flush=True)

    return invoke_driver(
        kernel,
        argv,
        prefetch,
        distance if prefetch else None,
    )
