# RAG-based-Teaching-Assistant
Ask questions on your videos and get timestamped answers using RAG + local LLM.
This project helps you query course videos using natural language.
It converts videos into embeddings and uses an LLM to answer questions with timestamps and video references.

 How to Set Up the Project
1. Clone the repository
git clone <your-repo-link>
cd <project-folder>

2. Add your videos
Create a folder named:
videos/
Put all your course videos inside this folder.

3. Convert videos to audio (MP3)
You need to convert videos into audio before processing.
Use FFmpeg:
 
4. Generate transcripts
Use a speech-to-text model (e.g., Whisper)
Extract timestamps and text chunks
Save output as JSON

Example format:

[
  {
    "start": 0.0,
    "end": 10.5,
    "text": "Introduction to CSS"
  }
]

5. Create embeddings
Convert text chunks into embeddings using:
bge-m3 (via Ollama)
Store embeddings using:
joblib.dump(df, "embeddings.joblib")

6. Run Ollama (Local LLM)

Start Ollama and pull required models:

ollama pull bge-m3
ollama pull deepseek-r1

7. Run the project
python main.py

You’ll be prompted:

Question:
Working
User asks a question
Query is converted into embedding
Similar video chunks are retrieved
LLM generates answer using those chunks
 Features
Semantic search over video content
Timestamp-based answers
Works fully offline (local LLM)
Lightweight RAG pipeline
 Notes
Ensure Ollama is running on:
http://localhost:11434
If embeddings fail → check model availability
If answers are wrong → improve chunking or transcripts
Future Improvements
Add Streamlit UI
Use FAISS for faster retrieval
Add chat history
Improve prompt engineering

BY-
Siddhant Nayak
