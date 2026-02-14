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
# Delete by condition
# -----------------------
expr = 'text like "This is sample text 3"'
delete_result = collection.delete(expr)

print(f"🗑️ Delete executed: {delete_result}")

# -----------------------
# Flush (important)
# -----------------------
collection.flush()
print("💾 Delete flushed")

# -----------------------
# Entity count
# -----------------------
print("📊 Remaining entities:", collection.num_entities)

