# Use Python 3.11 as the base image
FROM python:3.11-slim

# Set working directory inside container
WORKDIR /app

# Copy requirements file
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY app.py .

# Expose application port
EXPOSE 5000

# Start Flask application
CMD ["python", "app.py"]
