from pathlib import Path
from clean_br_csv import clean_hr_csv, clean_rbi_csv


def ensure_directories():
    base_dir = Path(__file__).resolve().parent
    processed_dir = base_dir / "data" / "processed"

    processed_dir.mkdir(parents=True, exist_ok=True)


def main():
    ensure_directories()

    print("Starting cleaning process...\n")

    clean_hr_csv()
    clean_rbi_csv()

    print("\nAll cleaning complete.")


if __name__ == "__main__":
    main()