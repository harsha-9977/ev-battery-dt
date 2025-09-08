# model_api/train_baseline.py
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from joblib import dump
import os

os.makedirs(".", exist_ok=True)

# create synthetic training data (toy baseline)
N = 5000
rng = np.random.default_rng(42)
pack_voltage = rng.normal(300, 2, N)
current = rng.normal(0, 30, N)
temperature = rng.normal(25, 5, N)
soc = rng.uniform(5, 95, N)

# synthetic target (soh) - simple physics-ish relation
soh = 100 - (np.clip((100 - soc) / 10 + (temperature - 25) / 10 + np.abs(current) / 200, 0, 10))

df = pd.DataFrame({
    "pack_voltage": pack_voltage,
    "current": current,
    "temperature": temperature,
    "soc": soc,
    "soh": soh
})

X = df[["pack_voltage", "current", "temperature", "soc"]]
y = df["soh"]

model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X, y)

dump(model, "model.joblib")
print("Saved model.joblib (size: {:.1f} KB)".format((os.path.getsize('model.joblib')/1024)))
