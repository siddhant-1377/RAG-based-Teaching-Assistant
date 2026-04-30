import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import joblib
import requests
import json

df = joblib.load('embeddings.joblib')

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


def inference(prompt):
    r = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "deepseek-r1",
            "prompt": prompt,
            "stream": False   # ensure full response (not streaming)
        }
    )

    response = r.json()
    return response.get("response", "")  # return model output


incoming_query = input("Question: ")
question_embedding = create_embedding([incoming_query])

if not question_embedding:
    print("Embedding failed")
    exit()

# convert to proper shape (1D → then 2D)
question_embedding = np.array(question_embedding[0])

# finding cosine similarities
similarities = cosine_similarity(
    np.vstack(df['embedding']),
    question_embedding.reshape(1, -1)
).flatten()

# print(similarities)

top_result = 5
max_indx = similarities.argsort()[::-1][:top_result]

# print(max_indx)

new_df = df.loc[max_indx]
# print(new_df[["title", "number", "text"]])

prompt = f"""I am teaching this course .Here are video chunks containing video title,video number,start time in second,end time in seconds,the text at that time
{new_df[['title','number','start','end','text']].to_json(orient="records")}
---------------------------------------------
{incoming_query}
The user asked this question
related to the video chunks,you have to answer where and how much content is taught
where (in which video and at what timestamp) and guide the user.If user asks unrelated question tell him you can only access course related materials"""

with open("prompt.txt", "w") as f:
    f.write(prompt)

response = inference(prompt)
print(response)

with open("response.txt", "w") as f:
    f.write(response)