
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
import pickle

# === LOAD DATA ===
df = pd.read_csv("CarPrice_Assignment.csv")

# Extract brand/model name
df["CarModel"] = df["CarName"].str.title()
df["CarBrand"] = df["CarName"].str.split(" ").str[0].str.title()

# === FEATURE SELECTION ===
categorical_cols = [
    "CarModel", "CarBrand", "fueltype", "aspiration",
    "doornumber", "carbody", "drivewheel", "enginelocation",
    "enginetype", "cylindernumber", "fuelsystem"
]

numeric_cols = [
    "symboling", "wheelbase", "carlength", "carwidth", "carheight",
    "curbweight", "enginesize", "boreratio", "stroke",
    "compressionratio", "horsepower", "peakrpm", "citympg", "highwaympg"
]

X = df[categorical_cols + numeric_cols]
y = df["price"]

# === PREPROCESSOR ===
preprocessor = ColumnTransformer([
    ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_cols)
], remainder="passthrough")

# === MODEL ===
model = Pipeline(steps=[
    ("preprocess", preprocessor),
    ("rf", RandomForestRegressor(n_estimators=400, random_state=42))
])

# === TRAIN-TEST SPLIT ===
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# === TRAIN MODEL ===
model.fit(X_train, y_train)

# === SAVE MODEL ===
with open("model_car_price.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model trained and saved as model_car_price.pkl")
