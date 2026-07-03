"""Download the real Kaggle dataset for this project.

Requires the Kaggle API:
    pip install kaggle
    # place your token at ~/.kaggle/kaggle.json (chmod 600)

Usage:
    python data/download_data.py
"""
import os, subprocess, sys

SLUG = "vivek468/superstore-dataset-final"
DEST = os.path.dirname(os.path.abspath(__file__))


def main():
    try:
        subprocess.run(
            ["kaggle", "datasets", "download", "-d", SLUG, "-p", DEST, "--unzip"],
            check=True)
        print(f"Downloaded {SLUG} into {DEST}")
    except FileNotFoundError:
        sys.exit("kaggle CLI not found. Run: pip install kaggle")
    except subprocess.CalledProcessError as e:
        sys.exit(f"Download failed ({e}). Check your kaggle.json credentials.")


if __name__ == "__main__":
    main()
