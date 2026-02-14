from pymilvus import connections, utility

# -----------------------
# Config
# -----------------------
MILVUS_HOST = "localhost"
MILVUS_PORT = "19530"
COLLECTION_NAME = "example_collection"

# -----------------------
# Connect
# -----------------------
connections.connect(
    alias="default",
    host=MILVUS_HOST,
    port=MILVUS_PORT
)

# -----------------------
# Drop collection
# -----------------------
if utility.has_collection(COLLECTION_NAME):
    utility.drop_collection(COLLECTION_NAME)
    print(f"💥 Collection '{COLLECTION_NAME}' dropped")
else:
    print("⚠️ Collection does not exist")

