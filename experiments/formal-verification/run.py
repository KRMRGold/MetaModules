#!/usr/bin/env python3
"""Execute TLC locally; expected counterexamples are negative controls, not errors to hide."""
import argparse
import pathlib
import subprocess
import tempfile
import sys
import re

ROOT = pathlib.Path(__file__).resolve().parent
CASES = {
    "development": ("Workflow", {
        "none": None, "stale": "AcceptanceEvidence", "blocked": "AcceptanceEvidence",
        "skip_auth": "BuildAuthorized", "skip_review": "ReviewBeforeTest",
        "deadlock": "DEADLOCK", "reachable": "NoAcceptedState",
    }),
    "consent": ("Consent", {
        "none": None, "cached": "SafeExecution", "cross_scope": "SafeExecution",
        "forbidden": "SafeExecution", "replay": "ApprovalOwnedByPending", "backup": "SafeExecution",
        "reachable": "NoExecution",
    }),
}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("jar", type=pathlib.Path)
    parser.add_argument("--results", type=pathlib.Path, required=True)
    args = parser.parse_args()
    jar = args.jar.resolve(strict=True)
    out = args.results.resolve()
    out.mkdir(parents=True, exist_ok=True)
    failures = 0
    for domain, (module, variants) in CASES.items():
        for variant, invariant in variants.items():
            with tempfile.TemporaryDirectory(prefix="metamod-tlc-") as temp:
                work = pathlib.Path(temp)
                # TLC generates traces/metadata; keep those outside the source tree.
                for name in (f"{module}.tla", f"{variant}.cfg"):
                    (work / name).write_bytes((ROOT / domain / name).read_bytes())
                command = ["java", "-Xmx512m", "-XX:+UseParallelGC", "-cp", str(jar),
                           "tlc2.TLC", "-workers", "1", "-config", f"{variant}.cfg", f"{module}.tla"]
                try:
                    r = subprocess.run(command, cwd=work, capture_output=True,
                                       text=True, timeout=120)
                    log = r.stdout + r.stderr
                    code = r.returncode
                except subprocess.TimeoutExpired as ex:
                    log = (ex.stdout or b"").decode(errors="replace") + "\nTIMEOUT"
                    code = -1
                (out / f"{domain}-{variant}.txt").write_text(log, encoding="utf-8")
                if invariant is None:
                    ok = code == 0 and "Model checking completed. No error has been found." in log
                elif invariant == "DEADLOCK":
                    ok = code != 0 and "Deadlock reached" in log
                else:
                    ok = code != 0 and f"Invariant {invariant} is violated" in log
                count = re.search(r"([\d,]+) states generated, ([\d,]+) distinct states found", log)
                print(f"{domain}/{variant}: {'PASS' if ok else 'FAIL'} (exit {code}; "
                      f"{' / '.join(count.groups()) if count else 'state counts unavailable'}; "
                      f"{invariant or 'no violation expected'})", flush=True)
                failures += not ok
    return int(failures != 0)

if __name__ == "__main__":
    sys.exit(main())
