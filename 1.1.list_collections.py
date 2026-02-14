from pymilvus import connections, utility

# -----------------------
# Connection Config
# -----------------------
MILVUS_HOST = "localhost"
MILVUS_PORT = "19530"
# -----------------------
# Connect
# -----------------------
connections.connect(
    alias="default",
    host=MILVUS_HOST,
    port=MILVUS_PORT
)
# -----------------------
# List Collections
# -----------------------
collections = utility.list_collections()
print("📋 Collections in Milvus:", collections)
