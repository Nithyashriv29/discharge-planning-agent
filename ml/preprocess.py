import pandas as pd

def load_and_preprocess(csv_path):
    df = pd.read_csv(csv_path)

    print("Columns:", df.columns.tolist())

    SELECTED_FEATURES = [
    "gender",
    "bmi",
    "pulse",
    "respiration",
    "glucose",
    "creatinine"
]


    target = "lengthofstay"

    # 🔥 FIX: Convert '5+' → 5
    df["rcount"] = df["rcount"].replace("5+", 5)

    # 🔥 Convert everything to numeric safely
    for col in features + [target]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # 🔥 Drop rows with invalid values
    df = df.dropna()

    X = df[features]
    y = df[target]

    return X, y
