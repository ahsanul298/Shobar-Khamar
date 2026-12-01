import os
from pathlib import Path


BASE_URL = os.getenv("TEST_URL", "https://www.shobarkhamar.com/bn/")
WAIT_SECONDS = 20
PROJECT_ROOT = Path(__file__).resolve().parents[1]
SCREENSHOT_DIR = Path(
    os.getenv("SCREENSHOT_DIR", str(PROJECT_ROOT / "artifacts" / "screenshots"))
)
HEADLESS = os.getenv("HEADLESS", "1").lower() not in {"0", "false", "no"}
