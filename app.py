from flask import Flask, render_template, request, redirect, url_for, flash, session
import os
import joblib
import numpy as np
from PIL import Image
from werkzeug.utils import secure_filename

# Flask Setup
app = Flask(__name__)
# A secret key is required for flash messages
app.config['SECRET_KEY'] = 'your_strong_secret_key_here' 
app.config['UPLOAD_FOLDER'] = 'static/uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Load Scikit-learn Model & Classes
model_path = 'models/savedmodel.pth'
if not os.path.exists(model_path):
    print(f"Error: Model file '{model_path}' not found.")
    print("Please run train.py first to generate the model.")
    # In a real app, you might exit or raise an error
    model = None 
else:
    model = joblib.load(model_path)
    # Get the classes (equivalent to np.unique(y) from training)
    classes = model.classes_

# Helper: Preprocess Uploaded Image
def preprocess_image(image_path):
    """Convert to grayscale, resize to 64x64, flatten, and normalize."""
    # This will raise an exception if the file is not a valid image
    image = Image.open(image_path).convert('L')   # grayscale
    image = image.resize((64, 64))                # Olivetti size
    img_array = np.array(image).flatten() / 255.0
    return img_array.reshape(1, -1)


# Routes
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # Check if model is loaded
        if model is None:
            flash(f"Model not found at {model_path}. Please train the model.", "error")
            return redirect(request.url)

        # Check if the post request has the file part
        if 'image' not in request.files:
            flash('No file part')
            return redirect(request.url)

        file = request.files['image']

        # If the user does not select a file, the browser submits an
        # empty file without a filename.
        if file.filename == '':
            flash('No selected file')
            return redirect(request.url)

        if file:
            # Secure the filename
            filename = secure_filename(file.filename)
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(file_path)

            try:
                # Preprocess
                img_data = preprocess_image(file_path)
                
                # Predict
                raw_prediction = model.predict(img_data)[0]
                probabilities = model.predict_proba(img_data)[0]
                confidence = round(np.max(probabilities) * 100, 2)
                
                # Ensure the prediction maps to our known classes
                if raw_prediction in classes:
                    final_class = raw_prediction
                else:
                    final_class = "Unknown"

                return render_template(
                    'index.html',
                    filename=filename,
                    prediction=f"Predicted Class: {final_class}",
                    confidence=f"{confidence:.2f}"
                )
            except Exception as e:
                # Catch errors from Image.open() or processing
                flash(f'Error processing image: {e}. Please upload a valid image file.')
                return redirect(request.url)

    return render_template('index.html')

# Run App
if __name__ == '__main__':
    app.run(debug=True)