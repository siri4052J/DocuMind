import os
from dotenv import load_dotenv
load_dotenv()
GROQ_MODEL = os.getenv('GROQ_MODEL', 'openai/gpt-oss-20b')
EMBEDDING_MODEL = os.getenv('EMBEDDING_MODEL', 'sentence-transformers/all-MiniLM-L6-v2')
