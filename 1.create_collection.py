from pymilvus import (
    connections,
    FieldSchema,
    CollectionSchema,
    DataType,
    Collection,
    utility
)

# -----------------------
# Milvus Connection
# -----------------------
MILVUS_HOST = "localhost"   # or docker service name if inside container
MILVUS_PORT = "19530"
COLLECTION_NAME = "example_collection"

connections.connect(
    alias="default",
    host=MILVUS_HOST,
    port=MILVUS_PORT
)

print("✅ Connected to Milvus")

# -----------------------
# Check if collection exists
# -----------------------
if utility.has_collection(COLLECTION_NAME):
    print(f"⚠️ Collection '{COLLECTION_NAME}' already exists")
    collection = Collection(COLLECTION_NAME)
else:
    print("📦 Creating new collection...")

    # -----------------------
    # Define Fields
    # -----------------------
    id_field = FieldSchema(
        name="id",
        dtype=DataType.INT64,
        is_primary=True,
        auto_id=True
    )

    embedding_field = FieldSchema(
        name="embedding",
        dtype=DataType.FLOAT_VECTOR,
        dim=384  # change this based on your embedding model
    )

    text_field = FieldSchema(
        name="text",
        dtype=DataType.VARCHAR,
        max_length=512
    )

    schema = CollectionSchema(
        fields=[id_field, embedding_field, text_field],
        description="Sample collection for embeddings"
    )

    collection = Collection(
        name=COLLECTION_NAME,
        schema=schema
    )

    print(f"🎉 Collection '{COLLECTION_NAME}' created successfully")

# -----------------------
# Create Index
# -----------------------
index_params = {
    "index_type": "IVF_FLAT",
    "metric_type": "L2",
    "params": {"nlist": 128}
}

collection.create_index(
    field_name="embedding",
    index_params=index_params
)

print("📊 Index created")

# -----------------------
# Load Collection
# -----------------------
collection.load()
print("🚀 Collection loaded and ready")

# -----------------------
# Print Schema
# -----------------------
print("\n📜 Collection Schema:")
for field in collection.schema.fields:
    print(f"- {field.name}: {field.dtype}")

