import json
import subprocess
import sys
import time
from pathlib import Path


def run_script(script: Path, data: bytes) -> tuple[bytes,
float]:
    t0 = time.perf_counter()
    p = subprocess.run(
        [sys.executable, str(script)],
        input=data,
        capture_output=True,
        timeout=10.0,
        check=True,
    )
    ms = (time.perf_counter() - t0) * 1000.0
    return p.stdout.replace(b"\r\n", b"\n"), ms


def verify_problem(slug: str) -> None:
    pdir = Path(__file__).resolve().parent / slug
    meta_text = (pdir /
                 "problem.json").read_text(encoding="utf-8")
    limit_ms = float(json.loads(meta_text)["timeLimitMs"])

    tests_dir = pdir / "tests"
    subprocess.run(
        [sys.executable, str(pdir / "gen.py"), str(tests_dir)],
        check=True,
    )

    brute = pdir / "brute.py"
    sol = pdir / "solution.py"
    in_files = sorted(tests_dir.glob("*.in"))
    if not in_files:
        raise RuntimeError(f"No .in files in {tests_dir}")

    for f in in_files:
        raw = f.read_bytes()
        sol_out, sol_ms = run_script(sol, raw)

        if "stress" not in f.stem:
            brute_out, _ = run_script(brute, raw)
            if brute_out != sol_out:
                raise AssertionError(f"Mismatch on {f.name}")

        if sol_ms > limit_ms:
            raise AssertionError(f"TLE on {f.name}: {sol_ms:.1f}ms")

        f.with_suffix(".out").write_bytes(sol_out)
        print(f"[PASS] {f.name:25s} ({sol_ms:6.1f} ms)")

    print(f"\nVerified {len(in_files)} tests for '{slug}'!")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python problems/verify_problem.py <slug>")
        sys.exit(1)
    verify_problem(sys.argv[1])
