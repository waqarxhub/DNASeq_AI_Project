# variant_effect_predictor.py

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import random

print("🧬 AI-Based Variant Effect Prediction Started...")

# ✅ Dummy Variant Data (for practice)
data = {
    "gene": random.choices(["TP53", "BRCA1", "EGFR", "APOE", "MYC"], k=50),
    "variant_type": random.choices(["missense", "nonsense", "synonymous", "frameshift", "intron"], k=50),
    "impact": random.choices(["pathogenic", "benign", "likely_benign"], k=50)
}

df = pd.DataFrame(data)
print("\n📄 Sample Variant Data:\n", df.head())

# ✅ Feature Encode
X = pd.get_dummies(df[["gene", "variant_type"]])
y = df["impact"]

# ✅ Train Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# ✅ AI Model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# ✅ Prediction
y_pred = model.predict(X_test)

# ✅ Accuracy
print("\n✅ Classification Report:\n")
print(classification_report(y_test, y_pred))

print("🎯 Variant Effect Prediction Completed Successfully!")
