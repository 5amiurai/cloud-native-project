"""
Task 3: Cloud-Native Data Processing with Serverless Functions
Simulated Azure Function using Azurite for local Blob Storage
"""

from azure.storage.blob import BlobServiceClient
import pandas as pd
import json
import io
from datetime import datetime
import os

# Azurite connection string (default local emulator)
AZURITE_CONNECTION_STRING = (
    "DefaultEndpointsProtocol=http;"
    "AccountName=devstoreaccount1;"
    "AccountKey=Eby8vdM02xNOcqFlqUwJPLlmEtlCDXJ1OUzFT50uSRZ6IFsuFq2UVErCz4I6tq/K1SZFPTOtr/KBHBeksoGMGw==;"
    "BlobEndpoint=http://127.0.0.1:10000/devstoreaccount1;"
)

# Configuration
CONTAINER_NAME = "datasets"
BLOB_NAME = "All_Diets.csv"
OUTPUT_DIR = "simulated_nosql"


def ensure_output_dir():
    """Create output directory if it doesn't exist"""
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        print(f"✓ Created output directory: {OUTPUT_DIR}")


def connect_to_azurite():
    """Connect to Azurite Blob Storage emulator"""
    print("\n" + "=" * 70)
    print("CONNECTING TO AZURITE BLOB STORAGE")
    print("=" * 70)
    
    try:
        blob_service_client = BlobServiceClient.from_connection_string(
            AZURITE_CONNECTION_STRING
        )
        print(f"✓ Connected to Azurite at: http://127.0.0.1:10000/devstoreaccount1")
        return blob_service_client
    except Exception as e:
        print(f"✗ Error connecting to Azurite: {str(e)}")
        print("\nMake sure Azurite is running!")
        print("Start Azurite with: azurite --silent --location ./azurite-data --debug ./azurite-debug.log")
        raise


def read_csv_from_blob(blob_service_client):
    """Read CSV file from Azurite Blob Storage"""
    print("\n" + "=" * 70)
    print("READING DATA FROM BLOB STORAGE")
    print("=" * 70)
    
    try:
        # Get container client
        container_client = blob_service_client.get_container_client(CONTAINER_NAME)
        
        # Check if container exists
        if not container_client.exists():
            print(f"✗ Container '{CONTAINER_NAME}' does not exist!")
            print(f"Creating container '{CONTAINER_NAME}'...")
            container_client.create_container()
            print(f"✓ Container '{CONTAINER_NAME}' created")
            return None
        
        print(f"✓ Container '{CONTAINER_NAME}' found")
        
        # Get blob client
        blob_client = container_client.get_blob_client(BLOB_NAME)
        
        # Check if blob exists
        if not blob_client.exists():
            print(f"✗ Blob '{BLOB_NAME}' does not exist in container!")
            print(f"\nPlease upload '{BLOB_NAME}' to the '{CONTAINER_NAME}' container using Azure Storage Explorer")
            return None
        
        print(f"✓ Blob '{BLOB_NAME}' found")
        
        # Download blob content
        print(f"Downloading blob data...")
        stream = blob_client.download_blob().readall()
        print(f"✓ Downloaded {len(stream)} bytes")
        
        # Read CSV into DataFrame
        df = pd.read_csv(io.BytesIO(stream))
        print(f"✓ Loaded dataset: {len(df)} records")
        
        return df
        
    except Exception as e:
        print(f"✗ Error reading from blob storage: {str(e)}")
        raise


def process_nutritional_data(df):
    """Process the nutritional data and calculate insights"""
    print("\n" + "=" * 70)
    print("PROCESSING NUTRITIONAL DATA")
    print("=" * 70)
    
    if df is None:
        print("✗ No data to process")
        return None
    
    # Calculate average macronutrients per diet type
    print("\nCalculating average macronutrients per diet type...")
    avg_macros = df.groupby('Diet_type')[['Protein(g)', 'Carbs(g)', 'Fat(g)']].mean()
    
    print("\nAverage Macronutrient Content:")
    print(avg_macros.round(2))
    
    # Find highest protein diet
    highest_protein_diet = avg_macros['Protein(g)'].idxmax()
    highest_protein_value = avg_macros['Protein(g)'].max()
    
    print(f"\n✓ Highest protein diet: {highest_protein_diet} ({highest_protein_value:.2f}g)")
    
    # Calculate total recipes per diet
    diet_counts = df['Diet_type'].value_counts()
    
    print(f"\n✓ Total recipes per diet:")
    for diet, count in diet_counts.items():
        print(f"  - {diet}: {count} recipes")
    
    return avg_macros, highest_protein_diet, diet_counts


def save_to_nosql(avg_macros, highest_protein_diet, diet_counts):
    """Save results to simulated NoSQL database (JSON file)"""
    print("\n" + "=" * 70)
    print("SAVING RESULTS TO SIMULATED NOSQL DATABASE")
    print("=" * 70)
    
    if avg_macros is None:
        print("✗ No data to save")
        return
    
    # Prepare results
    results = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "analysis_type": "nutritional_insights",
        "highest_protein_diet": {
            "diet_type": highest_protein_diet,
            "average_protein_g": float(avg_macros.loc[highest_protein_diet, 'Protein(g)'])
        },
        "average_macronutrients": avg_macros.reset_index().to_dict(orient='records'),
        "recipe_counts": diet_counts.to_dict(),
        "total_recipes_analyzed": int(diet_counts.sum())
    }
    
    # Save to JSON file (simulating NoSQL storage)
    output_file = os.path.join(OUTPUT_DIR, "nutritional_analysis_results.json")
    with open(output_file, 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"✓ Results saved to: {output_file}")
    
    # Also save a summary text file
    summary_file = os.path.join(OUTPUT_DIR, "analysis_summary.txt")
    with open(summary_file, 'w') as f:
        f.write("=" * 70 + "\n")
        f.write("SERVERLESS FUNCTION ANALYSIS SUMMARY\n")
        f.write("=" * 70 + "\n\n")
        f.write(f"Timestamp: {results['timestamp']}\n")
        f.write(f"Total Recipes Analyzed: {results['total_recipes_analyzed']}\n")
        f.write(f"Highest Protein Diet: {results['highest_protein_diet']['diet_type']}\n")
        f.write(f"Average Protein: {results['highest_protein_diet']['average_protein_g']:.2f}g\n\n")
        f.write("Average Macronutrients by Diet Type:\n")
        f.write("-" * 70 + "\n")
        for record in results['average_macronutrients']:
            f.write(f"{record['Diet_type']}: "
                   f"Protein={record['Protein(g)']:.2f}g, "
                   f"Carbs={record['Carbs(g)']:.2f}g, "
                   f"Fat={record['Fat(g)']:.2f}g\n")
        f.write("\n" + "=" * 70 + "\n")
    
    print(f"✓ Summary saved to: {summary_file}")
    
    return output_file


def main():
    """Main serverless function execution"""
    print("\n" + "=" * 70)
    print("TASK 3: SERVERLESS FUNCTION - NUTRITIONAL DATA PROCESSING")
    print("Simulating Azure Function with Azurite Blob Storage")
    print("=" * 70)
    
    try:
        # Ensure output directory exists
        ensure_output_dir()
        
        # Connect to Azurite
        blob_service_client = connect_to_azurite()
        
        # Read data from blob storage
        df = read_csv_from_blob(blob_service_client)
        
        if df is not None:
            # Process the data
            avg_macros, highest_protein_diet, diet_counts = process_nutritional_data(df)
            
            # Save results to simulated NoSQL
            output_file = save_to_nosql(avg_macros, highest_protein_diet, diet_counts)
            
            print("\n" + "=" * 70)
            print("SERVERLESS FUNCTION EXECUTION COMPLETED SUCCESSFULLY")
            print("=" * 70)
            print(f"\n✓ Results saved to: {OUTPUT_DIR}/")
            print(f"  - nutritional_analysis_results.json")
            print(f"  - analysis_summary.txt")
            
            return "Data processed and stored successfully"
        else:
            print("\n" + "=" * 70)
            print("SETUP REQUIRED")
            print("=" * 70)
            print("\nPlease complete the following steps:")
            print("1. Make sure Azurite is running")
            print("2. Upload All_Diets.csv to the 'datasets' container")
            print("3. Run this script again")
            
            return "Setup required - please upload data to Azurite"
            
    except Exception as e:
        print("\n" + "=" * 70)
        print("ERROR")
        print("=" * 70)
        print(f"\n✗ An error occurred: {str(e)}")
        raise


if __name__ == "__main__":
    result = main()
    print(f"\nFunction result: {result}")
