import pandas as pd
import numpy as np

# Load datasets
matches_df = pd.read_csv("data/class_ipl_22-26_datasett.csv")
players_df = pd.read_csv("data/IPLPlayerStatt.csv")

# Remove unnecessary index column
players_df = players_df.drop(columns=["Unnamed: 0"])

# Convert date column
matches_df["date"] = pd.to_datetime(
    matches_df["date"],
    dayfirst=True,
    errors="coerce"
)

# Handle zero-wicket bowling statistics
zero_wicket_mask = players_df["wickets"] == 0

players_df.loc[
    zero_wicket_mask,
    ["bowling_avg", "bowling_strike_rate"]
] = np.nan

# Display cleaned dataset information
print("MATCHES:", matches_df.shape)
print("PLAYERS:", players_df.shape)

print("\nRemaining columns:")
print(players_df.columns.tolist())

print("\nZero-wicket players:", zero_wicket_mask.sum())
# Save cleaned datasets
matches_df.to_csv("data/cleaned_ipl_matches.csv", index=False)

players_df.to_csv("data/cleaned_ipl_players.csv", index=False)

print("\nCleaned datasets saved successfully!")