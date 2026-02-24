import pandas as pd
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

# Clean Home Run CSV
def clean_hr_csv():
    raw_path = RAW_DIR / "hr_raw.csv"
    output_path = PROCESSED_DIR / "hr_clean.csv"

    df = pd.read_csv(raw_path)

    # Keep only first three columns (Rank, Player, HR)
    df = df.iloc[:, :3]
    df.columns = ["rank", "player_raw", "hr"]

    # Remove repeated header rows
    df = df[
        (df["rank"] != "Rank") &
        (df["player_raw"] != "Player (yrs, age)") &
        (df["hr"] != "HR")
    ]

    # Convert numeric columns, allow NaN for tied ranks
    df["rank"] = pd.to_numeric(df["rank"], errors="coerce")
    df["hr"] = pd.to_numeric(df["hr"], errors="coerce")

    # Forward-fill rank for tied rows
    df["rank"] = df["rank"].ffill()

    # Drop completely invalid rows
    df = df.dropna(subset=["rank", "hr"])

    # Extract player name
    df["player"] = df["player_raw"].str.extract(r"^(.*)\s\(")[0]

    # Remove trailing + or other non-letter characters
    df["player"] = df["player"].str.replace(r"[^\w\s]", "", regex=True).str.strip()

    # Drop raw player column
    df = df.drop(columns=["player_raw"])

    # Reorder columns
    df = df[["rank", "player", "hr"]]

    df.to_csv(output_path, index=False)
    print("HR CSV cleaned successfully.")

# Clean RBI csv
def clean_rbi_csv():
    raw_path = RAW_DIR / "rbi_raw.csv"
    output_path = PROCESSED_DIR / "rbi_clean.csv"

    df = pd.read_csv(raw_path)

    # Keep only first three columns (Rank, Player, RBI)
    df = df.iloc[:, :3]
    df.columns = ["rank", "player_raw", "rbi"]

    # Remove repeated header rows
    df = df[
        (df["rank"] != "Rank") &
        (df["player_raw"] != "Player (yrs, age)") &
        (df["rbi"] != "RBI")
    ]

    # Convert numeric columns, allow NaN for tied ranks
    df["rank"] = pd.to_numeric(df["rank"], errors="coerce")
    df["rbi"] = pd.to_numeric(df["rbi"], errors="coerce")

    # Forward-fill rank for tied rows
    df["rank"] = df["rank"].ffill()

    # Drop completely invalid rows
    df = df.dropna(subset=["rank", "rbi"])

    # Extract player name (without age)
    df["player"] = df["player_raw"].str.extract(r"^(.*)\s\(")[0]

    # Remove trailing + or other non-letter characters
    df["player"] = df["player"].str.replace(r"[^\w\s]", "", regex=True).str.strip()

    # Drop raw player column
    df = df.drop(columns=["player_raw"])

    # Reorder columns
    df = df[["rank", "player", "rbi"]]

    df.to_csv(output_path, index=False)
    print("RBI CSV cleaned successfully.")


if __name__ == "__main__":
    clean_rbi_csv()