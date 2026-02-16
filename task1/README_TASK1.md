# Task 1: Dataset Analysis and Insights

## Overview
This directory contains all the necessary files to complete Task 1 of the cloud-native application project. The task focuses on analyzing the `All_Diets.csv` dataset to extract nutritional insights.

## Files Created

### 1. `data_analysis.py`
The main Python script that performs all required analysis and generates visualizations.

**Features:**
- Loads and cleans the dataset (handles missing values)
- Calculates average macronutrient content per diet type
- Identifies top 5 protein-rich recipes for each diet type
- Finds the diet type with highest protein content
- Identifies most common cuisines per diet type
- Creates new metrics (Protein-to-Carbs ratio, Carbs-to-Fat ratio)
- Generates 4 visualizations
- Produces a comprehensive summary report

## Prerequisites

### Required Python Packages
```bash
pip install pandas matplotlib seaborn numpy
```

Or install all at once:
```bash
pip install pandas matplotlib seaborn numpy
```

### Dataset
You need to download the `All_Diets.csv` dataset from:
- **Kaggle:** https://www.kaggle.com/datasets/thedevastator/healthy-diet-recipes-a-comprehensive-dataset

Place the `All_Diets.csv` file in the same directory as `data_analysis.py`.

## How to Run

### Step 1: Ensure Prerequisites
Make sure you have:
- Python 3.x installed
- All required packages installed
- `All_Diets.csv` in the same directory

### Step 2: Run the Analysis
```bash
python3 data_analysis.py
```

### Step 3: Review Outputs
After running the script, you will get:

**Console Output:**
- Detailed analysis results printed to the terminal
- Statistics and calculations

**Generated Files:**
- `average_macronutrients_bar.png` - Bar chart of average macronutrients
- `macronutrient_heatmap.png` - Heatmap showing relationships
- `top_protein_recipes_scatter.png` - Scatter plot of top protein recipes
- `macronutrient_distributions.png` - Box plots showing distributions
- `analysis_summary_report.txt` - Text summary of all findings
- `All_Diets_processed.csv` - Cleaned dataset with new metrics

## Expected Outputs

### Visualizations
1. **Bar Chart:** Shows average protein, carbs, and fat for each diet type
2. **Heatmap:** Displays macronutrient relationships across diet types
3. **Scatter Plot:** Shows top 5 protein-rich recipes across cuisines
4. **Distribution Plots:** Box plots showing macronutrient distributions

### Analysis Results
- Average macronutrient content per diet type
- Top 5 protein-rich recipes for each diet
- Diet type with highest protein content
- Most common cuisines per diet type
- New calculated metrics for each recipe

## Deliverables for Submission

For Task 1, you need to submit:

1. **Python Script:** `data_analysis.py`
2. **Visualizations:** All 4 PNG files generated
3. **Screenshots:** Screenshots with date and time visible showing:
   - Running the script
   - Console output with calculations
   - Generated visualizations

## Tips for Screenshots

To capture screenshots with date and time:
- Use the `date` command in terminal before running the script
- Capture the terminal window showing the timestamp
- Open the generated images and capture them with system time visible

Example terminal commands:
```bash
# Show date and time
date

# Run the analysis
python3 data_analysis.py

# List generated files with timestamps
ls -lh *.png *.txt *.csv
```

## Troubleshooting

### "FileNotFoundError: All_Diets.csv"
- Ensure the CSV file is in the same directory as the script
- Check the filename matches exactly (case-sensitive)

### "ModuleNotFoundError"
- Install missing packages: `pip install <package_name>`
- Or install all: `pip install pandas matplotlib seaborn numpy`

### Visualization Issues
- If plots don't display, they are still saved as PNG files
- Check the current directory for the generated images

## Grading Criteria (20 marks)

- **Data Processing (8 marks):** Correct use of Pandas, proper calculations
- **Visualizations (8 marks):** Quality and accuracy of charts
- **Code Quality (4 marks):** Clean, documented, well-structured code

## Next Steps

After completing Task 1, you will move to:
- **Task 2:** Dockerizing the Data Processing Application
- **Task 3:** Cloud-Native Data Processing with Serverless Functions
- **Task 4:** CI/CD Pipeline Setup
- **Task 5:** Enhancement Research

Good luck with your analysis!
