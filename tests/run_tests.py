"""Headless verification tests for operating systems homework projects."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUILD_DIR = ROOT / "build"


def run_command(label, command, cwd=ROOT, timeout=30):
    try:
        result = subprocess.run(
            command,
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        success = result.returncode == 0
        status = "PASS" if success else "FAIL"
        print(f"[{status}] {label}")
        if not success:
            print(result.stderr.strip() or result.stdout.strip())
        return success
    except Exception as error:
        print(f"[ERROR] {label} | {type(error).__name__}: {error}")
        return False


def test_c_compilation():
    print("== C Compilation ==")
    passed = run_command("make all", ["make", "all"], timeout=60)
    if not passed:
        return False

    expected_bins = [
        "cpu-scheduling/fcfs",
        "cpu-scheduling/sjf_non_preemptive",
        "cpu-scheduling/round_robin",
        "cpu-scheduling/priority_non_preemptive",
        "process-management/shared_memory_basic",
        "process-management/shared_memory_producer_consumer",
        "process-management/random_walk_sequential",
        "process-management/random_walk_parallel",
    ]

    ok = True
    for binary in expected_bins:
        path = BUILD_DIR / binary
        exists = path.exists()
        status = "PASS" if exists else "FAIL"
        print(f"[{status}] build/{binary}")
        ok = ok and exists
    return ok


def test_bankers_algorithm_oop():
    print("\n== Banker's Algorithm (OOP) ==")
    script = ROOT / "deadlock-detection" / "bankers_algorithm_oop.py"
    result = subprocess.run(
        [sys.executable, str(script)],
        capture_output=True,
        text=True,
        timeout=10,
    )
    output = result.stdout
    success = (
        result.returncode == 0
        and "System is in a safe state" in output
        and "Safe sequence" in output
    )
    status = "PASS" if success else "FAIL"
    print(f"[{status}] bankers_algorithm_oop.py")
    if not success:
        print(output or result.stderr)
    return success


def test_bankers_algorithm_functional():
    print("\n== Banker's Algorithm (functional) ==")
    code = """
import sys
sys.path.insert(0, 'deadlock-detection')
from bankers_algorithm import calculateNeed, isSafe

P, R = 5, 3
avail = [3, 3, 2]
maxm = [[7,5,3],[3,2,2],[9,0,2],[2,2,2],[4,3,3]]
allot = [[0,1,0],[2,0,0],[3,0,2],[2,1,1],[0,0,2]]
processes = list(range(P))
ok = isSafe(processes, avail, maxm, allot, P, R)
raise SystemExit(0 if ok else 1)
"""
    result = subprocess.run(
        [sys.executable, "-c", code],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=10,
    )
    success = result.returncode == 0
    status = "PASS" if success else "FAIL"
    print(f"[{status}] bankers_algorithm.py")
    return success


def test_fcfs_execution():
    print("\n== FCFS sample run ==")
    binary = BUILD_DIR / "cpu-scheduling" / "fcfs"
    if not binary.exists():
        print("[FAIL] fcfs binary missing")
        return False

    input_data = "3\n1\n5\n2\n3\n3\n8\n"
    result = subprocess.run(
        [str(binary)],
        input=input_data,
        capture_output=True,
        text=True,
        timeout=5,
    )
    success = result.returncode == 0 and "Average Waiting Time" in result.stdout
    status = "PASS" if success else "FAIL"
    print(f"[{status}] fcfs sample execution")
    return success


def main():
    print("Running operating systems homework tests...\n")

    results = [
        test_c_compilation(),
        test_bankers_algorithm_oop(),
        test_bankers_algorithm_functional(),
        test_fcfs_execution(),
    ]

    passed = sum(results)
    total = len(results)
    print(f"\n{passed}/{total} test groups passed.")
    sys.exit(0 if passed == total else 1)


if __name__ == "__main__":
    main()
