# Task 2: Dockerizing the Data Processing Application

## Overview
This directory contains all the necessary files to complete Task 2 of the cloud-native application project. The task focuses on containerizing the data processing application using Docker and simulating deployment locally.

## Files Created

### 1. `Dockerfile`
A multi-stage Dockerfile that builds a lean and efficient container image for the Python application.

### 2. `docker-compose.yml`
A Docker Compose file to simulate container orchestration and deployment, making it easy to run the containerized application with a single command.

### 3. `.dockerignore`
This file excludes unnecessary files and directories from the Docker build context, resulting in a smaller and more secure Docker image.

### 4. `data_analysis.py`
The Python script from Task 1, modified to save output files to a dedicated `output` directory. This is crucial for persisting data when running inside a container.

### 5. `requirements.txt`
A list of all Python dependencies required to run the application.

## Prerequisites

### Required Software
- **Docker Desktop:** Ensure Docker Desktop is installed and running on your system. You can download it from the official Docker website.

## How to Run

### Step 1: Build the Docker Image
Open a terminal or command prompt in this directory and run the following command to build the Docker image:
```bash
docker build -t diet-analysis .
```

### Step 2: Run the Docker Container
Once the image is built, run the container using the following command:
```bash
docker run --rm -v "$(pwd)/output:/app/output" diet-analysis
```
This command does the following:
- `docker run`: Runs a command in a new container.
- `--rm`: Automatically removes the container when it exits.
- `-v "$(pwd)/output:/app/output"`: Mounts the local `output` directory into the `/app/output` directory inside the container. This is how you get the generated files back on your host machine.
- `diet-analysis`: The name of the image to run.

### Step 3: Run with Docker Compose
Alternatively, you can use Docker Compose to run the application:
```bash
docker-compose up --build
```
This command will build the image (if it doesn't exist) and run the container. The `output` directory will be automatically created and mounted.

### Step 4: Review Outputs
After running the container, you will find all the generated files in the `output` directory:
- `average_macronutrients_bar.png`
- `macronutrient_heatmap.png`
- `top_protein_recipes_scatter.png`
- `macronutrient_distributions.png`
- `analysis_summary_report.txt`
- `All_Diets_processed.csv`

## Deliverables for Submission

For Task 2, you need to submit:

1.  **Dockerfile:** The `Dockerfile` used to build the container image.
2.  **Screenshots:** Screenshots with date and time visible demonstrating:
    -   Docker image being built successfully.
    -   Docker container running locally and processing data.
    -   The `output` directory with all the generated files.
    -   (Optional) Docker image pushed to Docker Hub.
    -   (Optional) Docker container deployment simulated via Docker Compose.

## Next Steps

After completing Task 2, you will move on to:
- **Task 3:** Cloud-Native Data Processing with Serverless Functions
- **Task 4:** CI/CD Pipeline Setup
- **Task 5:** Enhancement Research

Good luck with your containerization!
