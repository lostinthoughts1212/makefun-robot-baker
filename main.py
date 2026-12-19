from pathlib import Path
import shutil


def main() -> None:
    src = Path(__file__).resolve().parent / "entry_final.jpg"
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.png")


if __name__ == "__main__":
    main()
