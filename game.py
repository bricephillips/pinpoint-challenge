import pandas as pd

# Load cleaned datasets
HR_FILE = "data/processed/hr_clean.csv"
RBI_FILE = "data/processed/rbi_clean.csv"

hr_df = pd.read_csv(HR_FILE)
rbi_df = pd.read_csv(RBI_FILE)

# Keep only top 100 for scoring
hr_df_top100 = hr_df[hr_df["rank"] <= 100]
rbi_df_top100 = rbi_df[rbi_df["rank"] <= 100]


def check_guess(stat_df, player_guess):
    """
    Returns rank if player is in top 100, None otherwise.
    Case-insensitive and strips extra spaces / non-breaking spaces.
    """
    # Normalize player names in DataFrame
    clean_names = (
        stat_df["player"]
        .str.replace("\xa0", " ", regex=False)
        .str.strip()
        .str.lower()   # convert to lowercase
    )

    # Normalize the guess
    guess = player_guess.replace("\xa0", " ").strip().lower()

    # Check for match
    match = stat_df[clean_names == guess]

    if match.empty:
        return None

    rank = int(match.iloc[0]["rank"])
    return rank if rank <= 100 else None


def select_stat():
    while True:
        stat = input("Select a stat to guess (HR or RBI): ").strip().upper()
        if stat in ["HR", "RBI"]:
            return stat
        else:
            print("Invalid input. Please choose 'HR' or 'RBI'.")


def play_game():
    print("Welcome to the Pinpoint Challenge!")
    stat = select_stat()
    stat_df = hr_df_top100 if stat == "HR" else rbi_df_top100

    score = 0
    strikes = 0
    MAX_STRIKES = 3

    print(f"\nYou are guessing top 100 {stat} leaders. You have {MAX_STRIKES} strikes.\n")

    while strikes < MAX_STRIKES:
        player_guess = input("Enter player name: ").strip()

        # Quit check
        if player_guess.lower() == "quit":
            print(f"Game ended early. Final score: {score}")
            return

        # Normalize guess and compare to CSV names (case-insensitive)
        match = stat_df[
            stat_df["player"]
            .str.replace("\xa0", " ", regex=False)
            .str.strip()
            .str.lower()
            == player_guess.lower()
        ]

        if match.empty:
            strikes += 1
            print(f"Strike! Total strikes: {strikes}/{MAX_STRIKES}\n")
        else:
            # Pull the player name from the CSV to preserve correct capitalization
            player_name_csv = match.iloc[0]["player"]
            rank = int(match.iloc[0]["rank"])
            stat_value = match.iloc[0][stat.lower()]  # hr or rbi
            score += rank
            print(
                f"Correct! {player_name_csv} is rank {rank} with {stat_value} {stat}."
                f" Current score: {score}\n"
            )

    print(f"Game over! Final score: {score}")


if __name__ == "__main__":
    play_game()