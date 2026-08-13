import pandas as pd
import numpy as np
import re

# Load the data you collected from the source pages.
# df = pd.read_csv("your_cleaned_data.csv")

# Inspect:
# print(df.head())
# print(df.info())

# Regex cleaning example:
# df["COLUMN"] = df["COLUMN"].astype(str).str.replace(r"\s+", " ", regex=True).str.strip()

# Basic operations:
# print(df["GROUP_COLUMN"].value_counts())
# print(np.mean(df["NUMBER_COLUMN"]))
# print(df.groupby("GROUP_COLUMN")["NUMBER_COLUMN"].mean())
# print(df.sort_values("NUMBER_COLUMN", ascending=False))
