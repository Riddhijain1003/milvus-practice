from pymilvus import connections, Collection
import random

# -----------------------
# Config
# -----------------------
MILVUS_HOST = "localhost"   # change to service name if inside docker
MILVUS_PORT = "19530"
COLLECTION_NAME = "example_collection"
VECTOR_DIM = 384

# -----------------------
# Connect to Milvus
# -----------------------
connections.connect(
    alias="default",
    host=MILVUS_HOST,
    port=MILVUS_PORT
)

print("✅ Connected to Milvus")

# -----------------------
# Load Collection
# -----------------------
collection = Collection(COLLECTION_NAME)
collection.load()

# -----------------------
# Prepare Data
# -----------------------
num_records = 5

embeddings = [
    [random.random() for _ in range(VECTOR_DIM)]
    for _ in range(num_records)
]

texts = [
    f"This is sample text {i}"
    for i in range(num_records)
]

# NOTE:
# id field is auto_id=True, so DO NOT pass ids
data = [
    embeddings,
    texts
]

# -----------------------
# Insert Data
# -----------------------
insert_result = collection.insert(data)

print(f"🎉 Inserted {len(insert_result.primary_keys)} records")

# -----------------------
# Flush (force write)
# -----------------------
collection.flush()
print("💾 Data flushed to disk")

# -----------------------
# Show entity count
# -----------------------
print("📊 Total entities:", collection.num_entities)

