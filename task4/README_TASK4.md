
# Task 4: CI/CD Pipeline with GitHub Actions

## Overview

This task involves setting up a Continuous Integration/Continuous Deployment (CI/CD) pipeline using **GitHub Actions**. This will automate the process of testing your code and building your Docker image every time you push changes to your GitHub repository.

## 🚀 What This Pipeline Does

1.  **Triggers on Push:** The pipeline automatically runs whenever you push code to the `main` or `master` branch.
2.  **Tests Python Environment:** It sets up a Python environment and verifies that the data analysis dependencies can be installed.
3.  **Builds Docker Image:** It builds the Docker image from your `task2/Dockerfile`.
4.  **Tests Docker Image:** It verifies that the Docker image was built successfully.
5.  **Pushes to Docker Hub (Optional):** If you provide your Docker Hub credentials, it will automatically push the new image to your Docker Hub account.

## 🛠️ What You Need to Do

### Step 1: Create a GitHub Repository

1.  Go to [https://github.com/new](https://github.com/new)
2.  Create a new **public** repository. You can name it `cloud-native-project` or something similar.
3.  **Do not** initialize it with a README, .gitignore, or license.

### Step 2: Push Your Project to GitHub

From your project folder in your Kali VM (`/mnt/hgfs/Cloud/project/cloud_native_project_submission/cloud_native_project`), run these commands:

```bash
# Initialize Git
git init
git branch -m main

# Add all your files
git add .

# Make your first commit
git commit -m "Initial commit: Tasks 1-3 complete"

# Add your GitHub repository as a remote
# Replace YOUR_USERNAME and YOUR_REPO with your details
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git

# Push your code to GitHub
git push -u origin main
```

### Step 3: Add GitHub Actions Workflow Files

1.  Copy the `.github` folder from `task4` into the root of your project.
2.  Your project structure should look like this:
    ```
    cloud-native-project/
    ├── .github/
    │   └── workflows/
    │       └── ci-cd-pipeline.yml
    ├── task1/
    ├── task2/
    ├── task3/
    └── ...
    ```
3.  Add, commit, and push these new files:
    ```bash
    git add .github/
    git commit -m "Add GitHub Actions CI/CD pipeline"
    git push
    ```

### Step 4: Watch the Pipeline Run

1.  Go to your GitHub repository page.
2.  Click on the **Actions** tab.
3.  You should see your `CI/CD Pipeline` running!
4.  Click on it to see the details of each job: `test-python-analysis`, `build-and-push-docker`, and `deploy-summary`.

### Step 5: (Optional) Add Docker Hub Credentials

If you want to automatically push your Docker image to Docker Hub:

1.  Go to your GitHub repository -> **Settings** -> **Secrets and variables** -> **Actions**.
2.  Click **New repository secret**.
3.  Create two secrets:
    -   **Name:** `DOCKER_USERNAME`
        -   **Value:** Your Docker Hub username
    -   **Name:** `DOCKER_PASSWORD`
        -   **Value:** Your Docker Hub password or an [Access Token](https://hub.docker.com/settings/security).

Now, every time you push, the pipeline will try to push the image to your Docker Hub account.

## 📸 Deliverables for Submission

For Task 4, you need to submit screenshots with the date and time visible, demonstrating:

1.  **GitHub Repository:** A screenshot of your GitHub repository showing all your project files.
2.  **Successful Pipeline Run:** A screenshot of the **Actions** tab showing a successful (green checkmark) run of the `CI/CD Pipeline`.
3.  **Job Details:** A screenshot showing the details of the `build-and-push-docker` job, with the log output visible.
4.  **(Optional) Docker Hub:** If you pushed the image, a screenshot of your Docker Hub repository showing the newly pushed image with a recent timestamp.

## 🎓 Grading: 20 marks

-   GitHub repository setup and code push (5 marks)
-   CI/CD pipeline configuration (5 marks)
-   Successful pipeline execution (5 marks)
-   Docker image build and test automation (3 marks)
-   Screenshots and documentation (2 marks)

Good luck!
