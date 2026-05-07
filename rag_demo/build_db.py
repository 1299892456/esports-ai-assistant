import chromadb

def get_chroma_collection():
    client = chromadb.Client()
    coll = client.get_or_create_collection(name="lol_guides")

    if coll.count() == 0:
        coll.add(
            documents=["德莱文玩法：接斧头叠加被动，快速滚雪球经济优势"],
            metadatas=[{"source": "lol_guide"}],
            ids=["1"]
        )
    return coll