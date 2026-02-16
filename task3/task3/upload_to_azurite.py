from azure.storage.blob import BlobServiceClient

AZURITE_CONNECTION_STRING = (
    "DefaultEndpointsProtocol=http;"
    "AccountName=devstoreaccount1;"
    "AccountKey=Eby8vdM02xNOcqFlqUwJPLlmEtlCDXJ1OUzFT50uSRZ6IFsuFq2UVErCz4I6tq/K1SZFPTOtr/KBHBeksoGMGw==;"
    "BlobEndpoint=http://127.0.0.1:10000/devstoreaccount1;"
 )

CONTAINER_NAME = "datasets"
BLOB_NAME = "All_Diets.csv"
LOCAL_FILE = "All_Diets.csv"

print("Connecting to Azurite...")
blob_service_client = BlobServiceClient.from_connection_string(AZURITE_CONNECTION_STRING)

print(f"Creating container '{CONTAINER_NAME}'...")
container_client = blob_service_client.get_container_client(CONTAINER_NAME)
try:
    container_client.create_container()
    print(f"✓ Container '{CONTAINER_NAME}' created")
except:
    print(f"✓ Container '{CONTAINER_NAME}' already exists")

print(f"Uploading '{LOCAL_FILE}' to blob storage...")
blob_client = container_client.get_blob_client(BLOB_NAME)
with open(LOCAL_FILE, "rb") as data:
    blob_client.upload_blob(data, overwrite=True)

print(f"✓ Successfully uploaded '{BLOB_NAME}' to container '{CONTAINER_NAME}'")
