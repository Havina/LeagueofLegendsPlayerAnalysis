import joblib
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# load trained model
model = joblib.load("model.pkl")

#extract pipeline parts
pre = model.named_steps["pre"]
clf = model.named_steps["clf"]

#get categoral feature names
cat_cols = pre.transformers_[0][2]
encoder = pre.transformers_[0][1]
cat_features = encoder.get_feature_names_out(cat_cols)

#numeric features
num_features = pre.transformers_[1][2]

#combine all feature names
all_features = list(cat_features) + list(num_features)

#feature importances from RandomForest
importances = clf.feature_importances_

#Build dataframe
df = pd.DataFrame({
    "feature": all_features,
    "importance": importances
})

df = df.sort_values("importance", ascending=False)

print(df.head(20))

#plot top 20
plt.figure(figsize=(10,8))
plt.barh(df["feature"].head(20), df["importance"].head(20))
plt.gca().invert_yaxis()
plt.title("Top 20 Feature Importances (RandomForest)")
plt.xlabel("Importance")
plt.tight_layout()
plt.show()

