# Cloud-Native Application Project

**Course:** Cloud Computing  
**Semester:** Winter 2026  
**Project:** Cloud-Native Data Processing Application

## Project Overview

This project involves designing and developing a cloud-native application that processes and analyzes the `All_Diets.csv` dataset using Azure cloud services. The focus is on extracting nutritional insights related to macronutrient content (protein, carbs, fat) for various diet types and cuisines.

## Project Structure

```
cloud_native_project/
├── README.md                          # This file - Main project documentation
├── task1/                             # Task 1: Dataset Analysis and Insights
│   ├── data_analysis.py              # Python script for data analysis
│   ├── requirements.txt              # Python dependencies
│   ├── All_Diets.csv                 # Original dataset
│   ├── All_Diets_processed.csv       # Processed dataset with new metrics
│   ├── *.png                         # Generated visualizations (4 files)
│   ├── analysis_summary_report.txt   # Analysis summary
│   ├── README_TASK1.md               # Task 1 documentation
│   ├── QUICKSTART.md                 # Quick start guide
│   └── TASK1_COMPLETION_SUMMARY.md   # Completion summary
│
├── task2/                             # Task 2: Dockerizing the Application
│   ├── Dockerfile                    # Docker configuration
│   ├── docker-compose.yml            # Docker Compose configuration
│   ├── .dockerignore                 # Docker ignore file
│   ├── data_analysis.py              # Docker-optimized Python script
│   ├── requirements.txt              # Python dependencies
│   ├── All_Diets.csv                 # Dataset
│   ├── output/                       # Output directory for generated files
│   └── README_TASK2.md               # Task 2 documentation
│
├── task3/                             # Task 3: Serverless Functions (Coming soon)
├── task4/                             # Task 4: CI/CD Pipeline (Coming soon)
└── task5/                             # Task 5: Enhancement Research (Coming soon)
```

## Tasks Overview

### ✅ Task 1: Dataset Analysis and Insights (20 marks) - COMPLETE
**Objective:** Analyze the All_Diets.csv dataset using Python and create visualizations.

**Deliverables:**
- Python script (`data_analysis.py`)
- 4 visualizations (PNG files)
- Analysis summary report
- Screenshots with date/time

**Key Findings:**
- Total recipes analyzed: 7,806
- Diet types: 5 (Paleo, Vegan, Keto, Mediterranean, DASH)
- Highest protein diet: Keto (101.27g average)
- Highest carb diet: Vegan (254.00g average)

### ✅ Task 2: Dockerizing the Data Processing Application (20 marks) - IN PROGRESS
**Objective:** Containerize the data processing application using Docker.

**Deliverables:**
- Dockerfile
- docker-compose.yml
- Screenshots showing Docker build and run
- (Optional) Docker Hub push

**Technologies:**
- Docker
- Docker Compose
- Python 3.9

### 🔄 Task 3: Cloud-Native Data Processing with Serverless Functions (20 marks)
**Objective:** Implement serverless functions using Azurite for local simulation.

**Technologies:**
- Azure Functions (simulated locally)
- Azurite (Azure Blob Storage emulator)
- NoSQL database (MongoDB or JSON)

### 🔄 Task 4: CI/CD Pipeline Setup (20 marks)
**Objective:** Automate deployment using GitHub Actions.

**Technologies:**
- GitHub Actions
- Docker
- CI/CD workflows

### 🔄 Task 5: Enhancement Research & Implementation (5 marks)
**Objective:** Research and implement two enhancements to improve the application.

**Options:**
- Multi-stage Docker builds
- Serverless optimization
- Database query optimization

### 📹 Video Presentation (10 marks)
**Objective:** Present the project with all team members visible.

### 📊 Contribution Report (5 marks)
**Objective:** Document individual contributions and collaboration.

## Dataset Information

**Source:** [Kaggle - Diets, Recipes And Their Nutrients](https://www.kaggle.com/datasets/thedevastator/healthy-diet-recipes-a-comprehensive-dataset)

**Columns:**
- Diet_type
- Recipe_name
- Cuisine_type
- Protein(g)
- Carbs(g)
- Fat(g)
- Extraction_day
- Extraction_time

## Technologies Used

- **Programming Language:** Python 3.9+
- **Data Analysis:** Pandas, NumPy
- **Visualization:** Matplotlib, Seaborn
- **Containerization:** Docker, Docker Compose
- **Cloud Services:** Azure (simulated with Azurite)
- **CI/CD:** GitHub Actions
- **Version Control:** Git, GitHub

## Prerequisites

- Python 3.9 or higher
- Docker Desktop
- Git
- Visual Studio Code or PyCharm (recommended)
- Azure Storage Explorer (for Task 3)

## Getting Started

### Task 1: Data Analysis
```bash
cd task1
pip install -r requirements.txt
python data_analysis.py
```

### Task 2: Docker
```bash
cd task2
docker-compose up --build
```

## Submission Guidelines

1. **Code Files:** All Python scripts, Dockerfiles, and configuration files
2. **Screenshots:** All screenshots with date/time visible
3. **Documentation:** README files and reports
4. **Video:** Team presentation video
5. **Contribution Report:** Individual contribution breakdown

**Format:** ZIP file containing the entire `cloud_native_project` folder

## Grading Breakdown (100 marks total)

| Task | Description | Marks |
|------|-------------|-------|
| Task 1 | Dataset Analysis & Insights | 20 |
| Task 2 | Dockerizing the Application | 20 |
| Task 3 | Serverless Data Processing | 20 |
| Task 4 | CI/CD Pipeline | 20 |
| Task 5 | Enhancement Research | 5 |
| Video | Team Presentation | 10 |
| Report | Contribution Report | 5 |
| **Total** | | **100** |

## Progress Tracker

- [x] Task 1: Dataset Analysis - **COMPLETE**
- [x] Task 2: Dockerizing - **IN PROGRESS**
- [ ] Task 3: Serverless Functions
- [ ] Task 4: CI/CD Pipeline
- [ ] Task 5: Enhancements
- [ ] Video Presentation
- [ ] Contribution Report

## Notes

- Keep all `.venv` and `.idea` folders out of submission
- Ensure all screenshots have visible date/time stamps
- Test Docker containers before submission
- Document all GitHub commits for contribution report

## Contact

For questions about the project, please contact your course instructor or TA.

---

**Last Updated:** February 15, 2026
