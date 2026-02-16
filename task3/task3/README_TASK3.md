'''
# Task 3: Cloud-Native Data Processing with Serverless Functions

## Overview

This task involves setting up a local Azure development environment using **Azurite** (an Azure Storage emulator) and **Azure Storage Explorer**. You will then run a Python script that acts as a serverless function to process data from the emulated Blob Storage and save the results to a simulated NoSQL database (a JSON file).

This setup mimics a real-world cloud-native workflow where a serverless function is triggered by data being uploaded to cloud storage.

## 🛠️ What You Need to Install

Here is a complete list of the software you need to install for this task.

### 1. Node.js and npm (Required for Azurite)

Azurite is a Node.js package, so you need Node.js and its package manager (npm) installed first.

-   **Download:** [https://nodejs.org/en/download/](https://nodejs.org/en/download/)
-   **Instructions:**
    1.  Download the **LTS (Long-Term Support)** version for your operating system (Windows, macOS, or Linux).
    2.  Run the installer and follow the on-screen instructions. Accept the default settings.
    3.  Verify the installation by opening a new terminal or command prompt and running:
        ```bash
        node -v
        npm -v
        ```
    4.  You should see the version numbers for both Node.js and npm.

### 2. Azurite (Azure Storage Emulator)

Azurite simulates Azure Blob, Queue, and Table storage services on your local machine.

-   **Installation (via npm):**
    1.  Open a new terminal or command prompt.
    2.  Run the following command to install Azurite globally:
        ```bash
        npm install -g azurite
        ```
-   **How to Run Azurite:**
    1.  Navigate to the `task3` directory in your project.
    2.  Run the following command to start the emulator:
        ```bash
        azurite --silent --location ./azurite-data --debug ./azurite-debug.log
        ```
    3.  This command starts Azurite and tells it to store data in an `azurite-data` folder inside your `task3` directory.
    4.  You should see a message indicating that Azurite has started.

### 3. Microsoft Azure Storage Explorer (GUI for Azurite)

This is a graphical tool that allows you to view and manage the data inside your local Azurite storage.

-   **Download:** [https://azure.microsoft.com/en-us/products/storage/storage-explorer/](https://azure.microsoft.com/en-us/products/storage/storage-explorer/)
-   **Instructions:**
    1.  Download and install the version for your operating system.
    2.  Follow the on-screen instructions.

### 4. Python Dependencies

You need to install the Azure SDK for Python to allow your script to communicate with Azurite.

-   **Installation (via pip):**
    1.  Navigate to the `task3` directory.
    2.  Install the required packages using the `requirements.txt` file:
        ```bash
        pip install -r requirements.txt
        ```

## 📋 Step-by-Step Setup and Execution

### Step 1: Start Azurite

1.  Open a terminal in the `task3` directory.
2.  Run the command:
    ```bash
    azurite --silent --location ./azurite-data --debug ./azurite-debug.log
    ```
3.  **Keep this terminal open.** Azurite must be running for the script to work.

### Step 2: Connect Azure Storage Explorer to Azurite

1.  Open Azure Storage Explorer.
2.  On the left-hand side, find the **Emulator & Attached** section.
3.  Expand it and go to **Storage Accounts** -> **(Emulator - Default Ports) (Key)**.
4.  Expand this, and you should see **Blob Containers**, **File Shares**, **Queues**, and **Tables**.

### Step 3: Create a Blob Container and Upload the Dataset

1.  In Azure Storage Explorer, right-click on **Blob Containers** and select **Create Blob Container**.
2.  Name the new container **`datasets`**.
3.  Click on the `datasets` container to open it.
4.  Click the **Upload** button, then select **Upload Files**.
5.  Select the `All_Diets.csv` file from your `task3` directory and click **Upload**.
6.  You should now see `All_Diets.csv` listed inside the `datasets` container.

### Step 4: Run the Serverless Function Script

1.  Open a **new terminal** (keep the Azurite terminal running).
2.  Navigate to the `task3` directory.
3.  Run the Python script:
    ```bash
    python serverless_function.py
    ```

### Step 5: Verify the Output

After the script runs, you should see:

1.  **Console Output:** The terminal will show the script connecting to Azurite, processing the data, and saving the results.
2.  **Generated Files:** Check the `simulated_nosql` folder inside `task3`. You will find:
    -   `nutritional_analysis_results.json`: The structured analysis results, simulating a NoSQL database record.
    -   `analysis_summary.txt`: A human-readable summary of the findings.

## 📸 Deliverables for Submission

For Task 3, you need to submit screenshots with the date and time visible, demonstrating:

1.  **Azurite Running:** A screenshot of the terminal where Azurite is running.
2.  **Azure Storage Explorer:** A screenshot showing the `datasets` container with the `All_Diets.csv` file uploaded.
3.  **Script Execution:** A screenshot of the terminal showing the successful execution of the `serverless_function.py` script.
4.  **Output Files:** A screenshot of the `simulated_nosql` folder showing the generated `nutritional_analysis_results.json` and `analysis_summary.txt` files.

Good luck!
'''))_fn_0] 2. Create a `package.json` for npm dependencies (specifically Azurite). 3. Create a `run_azurite.bat` and `run_azurite.sh` script to make it easy for the user to start Azurite. 4. Zip all the files for Task 3. 5. Deliver the files and instructions to the user. Let
