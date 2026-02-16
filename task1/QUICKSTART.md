# Quick Start Guide - Task 1

## Step-by-Step Instructions

### Step 1: Download the Dataset
1. Go to: https://www.kaggle.com/datasets/thedevastator/healthy-diet-recipes-a-comprehensive-dataset
2. Download the `All_Diets.csv` file
3. Place it in this directory (`~/cloud_native_project/task1/`)

### Step 2: Install Dependencies
```bash
cd ~/cloud_native_project/task1
pip3 install -r requirements.txt
```

Or install packages individually:
```bash
sudo pip3 install pandas matplotlib seaborn numpy
```

### Step 3: Run the Analysis
```bash
# Show current date and time (for screenshot)
date

# Run the analysis script
python3 data_analysis.py
```

### Step 4: View Results
```bash
# List all generated files
ls -lh *.png *.txt *.csv

# View the summary report
cat analysis_summary_report.txt
```

### Step 5: Capture Screenshots
Take screenshots showing:
1. Terminal with date/time and script execution
2. Console output with calculations
3. Each generated visualization (open the PNG files)
4. The summary report

## Expected Output Files

After running the script successfully, you should have:
- ✅ `average_macronutrients_bar.png`
- ✅ `macronutrient_heatmap.png`
- ✅ `top_protein_recipes_scatter.png`
- ✅ `macronutrient_distributions.png`
- ✅ `analysis_summary_report.txt`
- ✅ `All_Diets_processed.csv`

## Troubleshooting

**Problem:** "No such file or directory: 'All_Diets.csv'"
- **Solution:** Make sure you've downloaded and placed the CSV file in this directory

**Problem:** "ModuleNotFoundError: No module named 'pandas'"
- **Solution:** Run `pip3 install -r requirements.txt`

**Problem:** Visualizations don't show on screen
- **Solution:** They are still saved as PNG files. Check the directory for the images.

## What This Script Does

1. **Loads** the All_Diets.csv dataset
2. **Cleans** the data by handling missing values
3. **Calculates** average macronutrients per diet type
4. **Identifies** top 5 protein-rich recipes per diet
5. **Finds** the diet with highest protein content
6. **Determines** most common cuisines per diet
7. **Creates** new metrics (ratios)
8. **Generates** 4 professional visualizations
9. **Produces** a comprehensive summary report

## Time Estimate
- Setup: 5-10 minutes
- Execution: 1-2 minutes
- Review: 10-15 minutes

Total: ~20-30 minutes

Good luck! 🚀
