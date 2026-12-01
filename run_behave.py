import subprocess
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent
REPORT_PATH = PROJECT_ROOT / "artifacts" / "reports" / "report.html"


def main():
    result = subprocess.run(
        [sys.executable, "-m", "behave", "-f", "html"],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )

    start = result.stdout.find("<!DOCTYPE HTML>")
    end = result.stdout.rfind("</html>")
    if start < 0 or end < start:
        sys.stdout.write(result.stdout)
        sys.stderr.write(result.stderr)
        print("Behave did not produce an HTML report.", file=sys.stderr)
        return result.returncode or 1

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(
        result.stdout[start : end + len("</html>")],
        encoding="utf-8",
    )

    console_output = result.stdout[:start] + result.stdout[end + len("</html>") :]
    sys.stdout.write(console_output)
    sys.stderr.write(result.stderr)
    print(f"HTML report: {REPORT_PATH}")
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
