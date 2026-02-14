from pymilvus import connections, Collection
import random

# -----------------------
# Config
# -----------------------
MILVUS_HOST = "localhost"
MILVUS_PORT = "19530"
COLLECTION_NAME = "example_collection"
VECTOR_DIM = 384

# -----------------------
# Connect
# -----------------------
connections.connect(
    alias="default",
    host=MILVUS_HOST,
    port=MILVUS_PORT
)

# -----------------------
# Load Collection
# -----------------------
collection = Collection(COLLECTION_NAME)
collection.load()

# -----------------------
# Query Vector
# -----------------------
query_vector = [random.random() for _ in range(VECTOR_DIM)]
# print("🔍 Query Vector:", query_vector)

# -----------------------
# Search
# -----------------------
results = collection.search(
    data=[query_vector],
    anns_field="embedding",
    param={
        "metric_type": "L2",
        "params": {"nprobe": 10}
    },
    limit=5,
    output_fields=["text"]
)

# -----------------------
# Print Results
# -----------------------
for hit in results[0]:
    print(f"ID: {hit.id}")
    print(f"Distance: {hit.distance}")
    print(f"Text: {hit.entity.get('text')}")
    print("-" * 30)

