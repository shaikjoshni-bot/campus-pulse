
import subprocess
import sys
import logging
from pathlib import Path

PROJECT_DIR = Path(__file__).parent
LOG_FILE = PROJECT_DIR / "logs" / "project.log"

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force=True
)

def run_module(filename):
    print(f"\n{'=' * 50}")
    print(f"Running: {filename}")
    print('=' * 50)

    logging.info("Starting %s", filename)

    try:
        subprocess.run(
            [sys.executable, str(PROJECT_DIR / filename)],
            cwd=PROJECT_DIR,
            check=True
        )
        logging.info("%s completed successfully", filename)

    except subprocess.CalledProcessError as error:
        logging.error("%s failed: %s", filename, error)
        print(f"Project stopped because {filename} failed.")
        raise


def main():
    print("CAMPUS PULSE - SMART CANTEEN ANALYTICS")
    print("Starting project pipeline...")

    modules = [
        "file_loader.py",
        "cleaning.py",
        "database.py",
        "analysis.py",
        "visuals.py",
        "utils.py"
    ]

    try:
        for module in modules:
            run_module(module)

        print("\nRunning automated tests...")
        subprocess.run(
            [
                sys.executable,
                "-m",
                "unittest",
                "discover",
                "-s",
                "tests",
                "-v"
            ],
            cwd=PROJECT_DIR,
            check=True
        )

        logging.info("Campus Pulse pipeline completed successfully")
        print("\nCAMPUS PULSE PROJECT COMPLETED SUCCESSFULLY!")

    except subprocess.CalledProcessError:
        print("\nPipeline failed. Check the error messages and project.log.")


if __name__ == "__main__":
    main()
