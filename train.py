import mlflow
import mlflow.sklearn
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# 1. Load dataset
data = load_iris()
X = data.data
y = data.target

# 2. Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 3. Start MLflow run
with mlflow.start_run():

    # 4. Model
    model = RandomForestClassifier(n_estimators=100)
    model.fit(X_train, y_train)

    # 5. Prediction
    preds = model.predict(X_test)

    # 6. Accuracy
    acc = accuracy_score(y_test, preds)

    # 7. Log to MLflow
    mlflow.log_param("model", "RandomForest")
    mlflow.log_param("n_estimators", 100)
    mlflow.log_metric("accuracy", acc)

    mlflow.sklearn.log_model(model, "model")

    print("Model trained successfully!")
    print("Accuracy:", acc)
