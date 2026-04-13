# Use the official Python 3.10 slim image
FROM python:3.10-slim

# Set the working directory to /app
WORKDIR /app

# Copy all project files into the working directory
COPY . .

# Install necessary requirements for the web server
RUN pip install --no-cache-dir fastapi uvicorn

# Ensure Python output is sent straight to the logs
ENV PYTHONUNBUFFERED=1

# Run the FastAPI application on port 7860 (default for Hugging Face Spaces)
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "7860"]
