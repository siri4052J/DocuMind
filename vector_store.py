class VectorStore:
    def __init__(self,chunks,embedder):
        import faiss
        if not chunks: raise ValueError('No chunks to index')
        self.chunks=chunks
        self.embedder=embedder
        vectors=embedder.encode([c.text for c in chunks])
        self.index=faiss.IndexFlatIP(vectors.shape[1])
        self.index.add(vectors)
    def search(self,question,k=5):
        scores,ids=self.index.search(self.embedder.encode([question]),min(k,len(self.chunks)))
        return [(self.chunks[int(i)],float(s)) for i,s in zip(ids[0],scores[0]) if i>=0]
