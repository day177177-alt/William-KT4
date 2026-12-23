"""Запуск анализа журнала команд."""
import argparse
from pathlib import Path

from src.analyze import analyze
from src.load import load
from src.report import save

ROOT = Path(__file__).resolve().parent


def run(path, folder):
    events, skipped = load(path)
    total, groups = analyze(events)
    return save(folder, total, groups, skipped)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="?", type=Path,
                        default=ROOT / "data/commands.csv")
    parser.add_argument("--out", type=Path, default=ROOT / "output")
    args = parser.parse_args()
    try:
        print(run(args.csv, args.out))
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
