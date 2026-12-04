from config import EMBEDDING_MODEL
class Embedder:
    def __init__(self):
        from sentence_transformers import SentenceTransformer
        self.model=SentenceTransformer(EMBEDDING_MODEL,device='cpu')
    def encode(self,texts):
        return self.model.encode(texts,normalize_embeddings=True,convert_to_numpy=True).astype('float32')
