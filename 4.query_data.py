from pymilvus import connections, Collection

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

collection = Collection(COLLECTION_NAME)
collection.load()

# -----------------------
# Query by condition
# -----------------------
results = collection.query(
    expr='text like "This is sample%"',
    output_fields=["id", "text"]
)

# -----------------------
# Print Results
# -----------------------
for r in results:
    print(r)

