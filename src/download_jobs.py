from datasets import load_dataset
import pandas as pd
import os


print("Downloading job dataset...")

dataset = load_dataset(
    "batuhanmtl/job-skill-set",
    split="train"
)

print(f"Total records: {len(dataset)}")

df = dataset.to_pandas()

print("\nColumns:")
print(df.columns.tolist())

os.makedirs("data/raw", exist_ok=True)

df.to_csv(
    "data/raw/job_postings_real.csv",
    index=False
)

print("\nDataset saved successfully!")
print("File: data/raw/job_postings_real.csv")

print("\nFirst 5 rows:")
print(
    df[
        [
            "job_title",
            "job_description",
            "job_skill_set"
        ]
    ].head()
)