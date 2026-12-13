# Base Image
FROM python:3.13.5-slim

# Set the working directory in the container
WORKDIR /app

# Copy only the requirements file first to leverage Docker layer caching
COPY requirements.txt .

# Install Python dependencies
# --no-cache-dir: Disables the cache, resulting in a smaller image
# --upgrade pip: Ensures we have the latest pip
# -r requirements.txt: Installs all packages from the file
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code into the /app directory
COPY . .

# Expose the port that gunicorn will run on
EXPOSE 8000

# Run the Application
# --bind 0.0.0.0:8000: Binds to all network interfaces on port 8000
# --workers 4: Number of worker processes for handling requests
# app:app: Tells gunicorn to run the 'app' object from the 'app.py' module
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "4", "app:app"]