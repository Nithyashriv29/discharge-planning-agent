import pandas as pd
import joblib
import os

from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error


# ===============================
# Paths (NO confusion anymore)
# ===============================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_PATH = os.path.join(BASE_DIR, "..", "dataset", "LengthOfStay.csv")
MODEL_DIR = os.path.join(BASE_DIR, "..", "api", "models")
MODEL_PATH = os.path.join(MODEL_DIR, "los_model.pkl")


print("📂 Current folder:", BASE_DIR)
print("📊 Training started...")


# ===============================
# Load dataset
# ===============================
df = pd.read_csv(DATA_PATH)

print("📑 Columns:", df.columns.tolist())


# ===============================
# Select features
# ===============================
FEATURES = [
    "glucose",
    "creatinine",
    "respiration",
    "pulse",
    "bmi"
]

TARGET = "lengthofstay"

X = df[FEATURES]
y = df[TARGET]


# ===============================
# Train-test split
# ===============================
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)


# ===============================
# Model training
# ===============================
model = RandomForestRegressor(
    n_estimators=150,
    max_depth=12,
    random_state=42
)

model.fit(X_train, y_train)


# ===============================
# Evaluation
# ===============================
preds = model.predict(X_test)
mae = mean_absolute_error(y_test, preds)

print(f"✅ MAE (Average Error): {mae:.2f} days")


# ===============================
# Save model safely
# ===============================
os.makedirs(MODEL_DIR, exist_ok=True)
joblib.dump(model, MODEL_PATH)

print("🎉 Model saved successfully at:")
print(MODEL_PATH)
