
"""
Turn the raw obesity survey into the single flat table Power BI loads.

Source: UCI Machine Learning Repository, dataset 544,
"Estimation of obesity levels based on eating habits and physical condition"
  https://archive.ics.uci.edu/dataset/544/
Licence: CC BY 4.0

What this script does, and why each step is here:

  1. renames the survey codes to names a human can read in a slicer
  2. rounds the 1-3 ordinal answers to whole numbers (they arrive as 2.4200001)
  3. computes BMI from height and weight, and both the WHO BMI band and the
     survey's own seven-class label, because they disagree in places
  4. adds age bands, because age in single years is useless as a slicer
  5. adds an explicit sort order for the obesity level, so Power BI does not
     sort "Obesity_Type_III" before "Obesity_Type_I" alphabetically
  6. writes one CSV with no blanks, no codes and no accents in column names

Usage:
    python data/prep_powerbi_data.py

If you want this dashboard to show your own extract instead of the 2,111-row
public survey, drop your file at data/raw/train.csv with the same column names
and run the script again. Nothing else in the pack changes.
"""

from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
RAW_DIR = HERE / "raw"
OUT = HERE / "obesity_clean.csv"

LEVELS = {
    "Insufficient_Weight": ("Insufficient weight", 1),
    "Normal_Weight": ("Normal weight", 2),
    "Overweight_Level_I": ("Overweight I", 3),
    "Overweight_Level_II": ("Overweight II", 4),
    "Obesity_Type_I": ("Obesity I", 5),
    "Obesity_Type_II": ("Obesity II", 6),
    "Obesity_Type_III": ("Obesity III", 7),
}


def bmi_band(bmi: float) -> str:
    if bmi < 18.5:
        return "Underweight"
    if bmi < 25:
        return "Normal"
    if bmi < 30:
        return "Overweight"
    return "Obese"


def age_band(age: float) -> str:
    if age < 18:
        return "1. under 18"
    if age < 25:
        return "2. 18-24"
    if age < 35:
        return "3. 25-34"
    if age < 45:
        return "4. 35-44"
    return "5. 45 and over"


def main() -> None:
    candidates = [RAW_DIR / "train.csv", RAW_DIR / "obesity_raw.csv"]
    raw_path = next((p for p in candidates if p.exists()), None)
    if raw_path is None:
        raise SystemExit(f"no raw file in {RAW_DIR}. Put obesity_raw.csv there.")
    print(f"reading {raw_path.name}")

    df = pd.read_csv(raw_path)
    df.columns = [c.strip() for c in df.columns]

    out = pd.DataFrame(index=df.index)
    out["respondent_id"] = np.arange(1, len(df) + 1)
    out["gender"] = df["Gender"].str.strip()
    out["age"] = df["Age"].round(1)
    out["age_band"] = out["age"].apply(age_band)
    out["height_m"] = df["Height"].round(3)
    out["weight_kg"] = df["Weight"].round(1)
    out["bmi"] = (df["Weight"] / df["Height"] ** 2).round(1)
    out["bmi_category"] = out["bmi"].apply(bmi_band)
    out["is_obese"] = (out["bmi"] >= 30).astype(int)

    level = df["NObeyesdad"].str.strip()
    out["obesity_level"] = level.map(lambda v: LEVELS[v][0])
    out["obesity_level_order"] = level.map(lambda v: LEVELS[v][1])

    out["family_history"] = df["family_history_with_overweight"].str.strip().str.capitalize()
    out["high_caloric_food"] = df["FAVC"].str.strip().str.capitalize()
    out["vegetable_level"] = df["FCVC"].round(0).astype(int)
    out["meals_per_day"] = df["NCP"].round(0).astype(int)
    out["food_between_meals"] = df["CAEC"].str.strip().str.capitalize()
    out["smoker"] = df["SMOKE"].str.strip().str.capitalize()
    out["water_level"] = df["CH2O"].round(0).astype(int)
    out["calorie_monitoring"] = df["SCC"].str.strip().str.capitalize()
    out["exercise_level"] = df["FAF"].round(0).astype(int)
    out["screen_time_level"] = df["TUE"].round(0).astype(int)
    out["alcohol"] = df["CALC"].str.strip().str.capitalize()
    out["transport"] = (df["MTRANS"].str.strip()
                        .str.replace("_", " ", regex=False)
                        .str.replace("Public Transportation", "Public transport", regex=False))

    out = out.drop_duplicates().reset_index(drop=True)
    out.to_csv(OUT, index=False, encoding="utf-8")

    print(f"wrote {OUT.name}: {len(out):,} rows x {out.shape[1]} columns")
    print(f"  dropped {len(df) - len(out)} duplicate rows")
    print(f"  obese by BMI >= 30: {out.is_obese.mean():.1%}")
    print(out.obesity_level.value_counts().to_string())


if __name__ == "__main__":
    main()
