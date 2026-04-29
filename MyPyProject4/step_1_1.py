from pathlib import Path

WORK_DIR = Path(__file__).parent
IN_DIR, IMG_DIR = WORK_DIR/"input", WORK_DIR/"img"

if __name__ == "__main__":
     IN_DIR.mkdir(exist_ok=True)
     IMG_DIR.mkdir(exist_ok=True)