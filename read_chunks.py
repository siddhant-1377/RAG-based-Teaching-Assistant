import requests
import os
import json
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import joblib
def create_embedding(text_list):
    r = requests.post(
        "http://localhost:11434/api/embed",
        json={
            "model": "bge-m3",
            "input": text_list
        }
    )

    data = r.json()


    if "embeddings" not in data:
        print("ERROR:", data)
        return []

    return data["embeddings"]


jsons = os.listdir("jsons")  # List all the jsons 
my_dicts = []
chunk_id = 0

for json_file in jsons:
    with open(f"jsons/{json_file}", encoding="utf-8") as f:
        content = json.load(f)

    print(f"Creating Embeddings for {json_file}")

    # handle both formats (dict OR list)
    if isinstance(content, dict):
        chunks = content.get("chunks", [])
    else:
        chunks = content

    # safe text extraction
    texts = [str(c.get('text')) for c in chunks if c.get('text')]

    if not texts:
        print(" No valid text found, skipping...")
        continue

    embeddings = create_embedding(texts)

    # attach embeddings safely
    emb_index = 0
    for chunk in chunks:
        if not chunk.get('text'):
            continue

        if emb_index >= len(embeddings):
            break

        chunk['chunk_id'] = chunk_id
        chunk['embedding'] = embeddings[emb_index]

        chunk_id += 1
        emb_index += 1
        my_dicts.append(chunk)

    


df = pd.DataFrame.from_records(my_dicts)
joblib.dump(df,'embeddings.joblib')

print(df)
incoming_query = input("Question: ")

