from pathlib import Path
import shutil
import argparse


def organize_files(directory, apply=False):
    folder = Path(directory).expanduser()

    if not folder.is_dir():
        raise ValueError("Invalid directory")

    for file in folder.iterdir():
        if not file.is_file() or file.name.startswith("."):
            continue

        category = file.suffix.lower().lstrip(".") or "other"
        destination = folder / category / file.name

        if destination.exists():
            print(f"Skipping: {file.name}")
            continue

        print(f"{file.name} -> {category}/")

        if apply:
            destination.parent.mkdir(exist_ok=True)
            shutil.move(str(file), str(destination))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Open Task Automation - File Organizer"
    )
    parser.add_argument("directory")
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()

    organize_files(args.directory, args.apply)
