import pandas as pd

df = pd.read_csv("outputs/match_results.csv")

print(df.head())

print("\nTotal Matches :", len(df))

print("\nEligible Students")

print(df[df["eligible"] == True])