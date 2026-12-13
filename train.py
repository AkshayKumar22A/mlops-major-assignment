import joblib
from sklearn.datasets import fetch_olivetti_faces
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
import os

# Define Model Directory
MODEL_DIR = 'models'
MODEL_PATH = os.path.join(MODEL_DIR, 'savedmodel.pth')

# Create Model Directory if it doesn't exist
os.makedirs(MODEL_DIR, exist_ok=True)
print(f"Model directory '{MODEL_DIR}' is ready.")

print("Starting data loading...")
# Load the Olivetti faces dataset
faces = fetch_olivetti_faces()
X, y = faces.data, faces.target
print(f"Data loaded. Features shape: {X.shape}, Target shape: {y.shape}")

# Split the data into 70% training and 30% testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, train_size=0.7, test_size=0.3, random_state=42, stratify=y
)
print(f"Data split. Train size: {X_train.shape[0]}, Test size: {X_test.shape[0]}")

# Initialize the Decision Tree Classifier
model = DecisionTreeClassifier(random_state=42)

# Train the model
print("Training model...")
model.fit(X_train, y_train)
print("Model training complete.")

# Save the trained model to the 'models' directory
joblib.dump(model, MODEL_PATH)
print(f"Model saved to {MODEL_PATH}")