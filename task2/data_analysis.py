"""
Data Analysis Script for All_Diets.csv Dataset
Task 2: Dockerized Version with Output Directory Support
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime
import os

# Set style for better-looking plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

# Output directory for generated files
OUTPUT_DIR = os.environ.get('OUTPUT_DIR', 'output')

def ensure_output_dir():
    """Create output directory if it doesn't exist"""
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        print(f"Created output directory: {OUTPUT_DIR}")

def get_output_path(filename):
    """Get full path for output file"""
    return os.path.join(OUTPUT_DIR, filename)

def load_and_clean_data(filepath):
    """Load the dataset and handle missing values"""
    print("=" * 60)
    print("LOADING AND CLEANING DATA")
    print("=" * 60)
    
    df = pd.read_csv(filepath)
    print(f"\nDataset loaded successfully!")
    print(f"Total records: {len(df)}")
    print(f"Columns: {list(df.columns)}")
    
    print("\nDataset Info:")
    print(df.info())
    
    print("\nMissing values before cleaning:")
    print(df.isnull().sum())
    
    numeric_columns = ['Protein(g)', 'Carbs(g)', 'Fat(g)']
    df[numeric_columns] = df[numeric_columns].fillna(df[numeric_columns].mean())
    
    print("\nMissing values after cleaning:")
    print(df.isnull().sum())
    
    return df

def calculate_average_macros(df):
    """Calculate the average macronutrient content for each diet type"""
    print("\n" + "=" * 60)
    print("CALCULATING AVERAGE MACRONUTRIENT CONTENT")
    print("=" * 60)
    
    avg_macros = df.groupby('Diet_type')[['Protein(g)', 'Carbs(g)', 'Fat(g)']].mean()
    print("\nAverage Macronutrient Content per Diet Type:")
    print(avg_macros.round(2))
    
    return avg_macros

def find_top_protein_recipes(df):
    """Find the top 5 protein-rich recipes for each diet type"""
    print("\n" + "=" * 60)
    print("TOP 5 PROTEIN-RICH RECIPES PER DIET TYPE")
    print("=" * 60)
    
    top_protein = df.sort_values('Protein(g)', ascending=False).groupby('Diet_type').head(5)
    
    for diet in df['Diet_type'].unique():
        print(f"\n{diet} Diet - Top 5 Protein-Rich Recipes:")
        diet_top = top_protein[top_protein['Diet_type'] == diet][['Recipe_name', 'Protein(g)', 'Cuisine_type']]
        print(diet_top.to_string(index=False))
    
    return top_protein

def find_highest_protein_diet(avg_macros):
    """Find the diet type with the highest protein content"""
    print("\n" + "=" * 60)
    print("DIET WITH HIGHEST PROTEIN CONTENT")
    print("=" * 60)
    
    highest_protein_diet = avg_macros['Protein(g)'].idxmax()
    highest_protein_value = avg_macros['Protein(g)'].max()
    
    print(f"\nDiet type with the highest average protein content: {highest_protein_diet}")
    print(f"Average protein content: {highest_protein_value:.2f}g")
    
    return highest_protein_diet

def find_common_cuisines(df):
    """Identify the most common cuisines for each diet type"""
    print("\n" + "=" * 60)
    print("MOST COMMON CUISINES PER DIET TYPE")
    print("=" * 60)
    
    common_cuisines = df.groupby('Diet_type')['Cuisine_type'].agg(lambda x: x.mode()[0] if not x.mode().empty else 'N/A')
    print("\nMost Common Cuisines:")
    print(common_cuisines)
    
    return common_cuisines

def create_new_metrics(df):
    """Create new metrics: Protein-to-Carbs ratio and Carbs-to-Fat ratio"""
    print("\n" + "=" * 60)
    print("CREATING NEW METRICS")
    print("=" * 60)
    
    df['Protein_to_Carbs_ratio'] = df['Protein(g)'] / df['Carbs(g)'].replace(0, np.nan)
    df['Carbs_to_Fat_ratio'] = df['Carbs(g)'] / df['Fat(g)'].replace(0, np.nan)
    
    print("\nNew metrics created:")
    print("- Protein-to-Carbs ratio")
    print("- Carbs-to-Fat ratio")
    
    print("\nSample of data with new metrics:")
    print(df[['Recipe_name', 'Diet_type', 'Protein(g)', 'Carbs(g)', 'Fat(g)', 
              'Protein_to_Carbs_ratio', 'Carbs_to_Fat_ratio']].head(10))
    
    return df

def create_visualizations(df, avg_macros, top_protein):
    """Create all required visualizations"""
    print("\n" + "=" * 60)
    print("CREATING VISUALIZATIONS")
    print("=" * 60)
    
    # 1. Bar chart
    print("\n1. Creating bar chart for average macronutrients...")
    plt.figure(figsize=(14, 6))
    avg_macros.plot(kind='bar', width=0.8)
    plt.title('Average Macronutrient Content by Diet Type', fontsize=16, fontweight='bold')
    plt.xlabel('Diet Type', fontsize=12)
    plt.ylabel('Average Content (g)', fontsize=12)
    plt.xticks(rotation=45, ha='right')
    plt.legend(title='Macronutrient', labels=['Protein', 'Carbs', 'Fat'])
    plt.tight_layout()
    output_file = get_output_path('average_macronutrients_bar.png')
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"   Saved: {output_file}")
    plt.close()
    
    # 2. Heatmap
    print("2. Creating heatmap for macronutrient relationships...")
    plt.figure(figsize=(12, 8))
    sns.heatmap(avg_macros.T, annot=True, fmt='.2f', cmap='YlGnBu', 
                cbar_kws={'label': 'Content (g)'}, linewidths=0.5)
    plt.title('Macronutrient Content Heatmap by Diet Type', fontsize=16, fontweight='bold')
    plt.xlabel('Diet Type', fontsize=12)
    plt.ylabel('Macronutrient', fontsize=12)
    plt.tight_layout()
    output_file = get_output_path('macronutrient_heatmap.png')
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"   Saved: {output_file}")
    plt.close()
    
    # 3. Scatter plot
    print("3. Creating scatter plot for top protein-rich recipes...")
    plt.figure(figsize=(14, 8))
    sns.scatterplot(data=top_protein, x='Cuisine_type', y='Protein(g)', 
                    hue='Diet_type', s=150, alpha=0.7, palette='Set2')
    plt.title('Top 5 Protein-Rich Recipes Across Cuisines and Diet Types', 
              fontsize=16, fontweight='bold')
    plt.xlabel('Cuisine Type', fontsize=12)
    plt.ylabel('Protein Content (g)', fontsize=12)
    plt.xticks(rotation=45, ha='right')
    plt.legend(title='Diet Type', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    output_file = get_output_path('top_protein_recipes_scatter.png')
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"   Saved: {output_file}")
    plt.close()
    
    # 4. Distribution plots
    print("4. Creating distribution plots for macronutrients...")
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))
    
    for idx, nutrient in enumerate(['Protein(g)', 'Carbs(g)', 'Fat(g)']):
        sns.boxplot(data=df, x='Diet_type', y=nutrient, ax=axes[idx], hue='Diet_type', legend=False, palette='Set3')
        axes[idx].set_title(f'{nutrient.split("(")[0]} Distribution by Diet Type', 
                           fontsize=12, fontweight='bold')
        axes[idx].set_xlabel('Diet Type', fontsize=10)
        axes[idx].set_ylabel(f'{nutrient}', fontsize=10)
        axes[idx].tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    output_file = get_output_path('macronutrient_distributions.png')
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"   Saved: {output_file}")
    plt.close()
    
    print("\nAll visualizations created successfully!")

def generate_summary_report(df, avg_macros, highest_protein_diet, common_cuisines):
    """Generate a summary report of the analysis"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    report = f"""
{'=' * 80}
DATASET ANALYSIS SUMMARY REPORT
Generated: {timestamp}
Running in Docker Container: {os.environ.get('HOSTNAME', 'localhost')}
{'=' * 80}

1. DATASET OVERVIEW
   - Total recipes: {len(df)}
   - Number of diet types: {df['Diet_type'].nunique()}
   - Number of cuisines: {df['Cuisine_type'].nunique()}
   - Diet types: {', '.join(df['Diet_type'].unique())}

2. AVERAGE MACRONUTRIENT CONTENT BY DIET TYPE
{avg_macros.round(2).to_string()}

3. HIGHEST PROTEIN DIET
   - Diet type: {highest_protein_diet}
   - Average protein: {avg_macros.loc[highest_protein_diet, 'Protein(g)']:.2f}g

4. MOST COMMON CUISINES BY DIET TYPE
{common_cuisines.to_string()}

5. NEW METRICS CREATED
   - Protein-to-Carbs ratio: Protein(g) / Carbs(g)
   - Carbs-to-Fat ratio: Carbs(g) / Fat(g)

6. VISUALIZATIONS GENERATED
   - average_macronutrients_bar.png
   - macronutrient_heatmap.png
   - top_protein_recipes_scatter.png
   - macronutrient_distributions.png

{'=' * 80}
ANALYSIS COMPLETE
{'=' * 80}
"""
    
    output_file = get_output_path('analysis_summary_report.txt')
    with open(output_file, 'w') as f:
        f.write(report)
    
    print(report)
    print(f"\nSummary report saved to: {output_file}")

def main():
    """Main function to execute the complete analysis"""
    print("\n" + "=" * 80)
    print("TASK 2: DOCKERIZED DATA ANALYSIS")
    print("All_Diets.csv Dataset Analysis - Running in Docker Container")
    print("=" * 80)
    
    ensure_output_dir()
    
    filepath = 'All_Diets.csv'
    
    try:
        df = load_and_clean_data(filepath)
        avg_macros = calculate_average_macros(df)
        top_protein = find_top_protein_recipes(df)
        highest_protein_diet = find_highest_protein_diet(avg_macros)
        common_cuisines = find_common_cuisines(df)
        df = create_new_metrics(df)
        create_visualizations(df, avg_macros, top_protein)
        generate_summary_report(df, avg_macros, highest_protein_diet, common_cuisines)
        
        output_file = get_output_path('All_Diets_processed.csv')
        df.to_csv(output_file, index=False)
        print(f"\nProcessed dataset saved to: {output_file}")
        
        print("\n" + "=" * 80)
        print("DOCKER CONTAINER EXECUTION COMPLETED SUCCESSFULLY")
        print("=" * 80)
        
    except FileNotFoundError:
        print(f"\nERROR: Could not find '{filepath}'")
        print("Please ensure the All_Diets.csv file is in the same directory as this script.")
    except Exception as e:
        print(f"\nERROR: An error occurred during analysis: {str(e)}")
        raise

if __name__ == "__main__":
    main()
