import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
import joblib

#load dataset
df = pd.read_csv("dataset.csv")

#features and label
X = df[["champion", "role", "kills", "deaths", "assists", "cs", "gold", "damage", "time"]]
y = df["win"]

#one hot encode champion + role
categorical = ["champion", "role"]
numeric = ["kills", "deaths", "assists", "cs", "gold", "damage", "time"]

preprocessor = ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical),
        ("num", "passthrough", numeric)
    ]
)

#Random Forest Model
model = Pipeline(steps=[
    ("pre", preprocessor),
    ("clf", RandomForestClassifier(
        n_estimators=200, 
        random_state=42,
        max_depth=None,
        min_samples_split=2,
        min_samples_leaf=1,
        bootstrap=True,
    ))
])

#Train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

#train model
model.fit(X_train, y_train)

#Evalulate
score = model.score(X_test,y_test)
print("Random Forest Accuracy:", score)

# Save trained model
joblib.dump(model, "model.pkl")
print("Model saved as model.pkl")

