# Task 2: Dockerizing the Data Processing Application
# Base image: Python 3.9 slim for smaller image size
FROM python:3.9-slim

# Set working directory inside the container
WORKDIR /app

# Copy requirements file first (for better caching)
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy all application files to the container
COPY . /app

# Set environment variables
ENV PYTHONUNBUFFERED=1

# Command to run the data analysis script
CMD ["python", "data_analysis.py"]
