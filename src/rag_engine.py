import os
import glob
from typing import List, Dict

try:
    import chromadb
    from chromadb.utils import embedding_functions
    CHROMA_AVAILABLE = True
except ImportError:
    CHROMA_AVAILABLE = False
    print("Warning: chromadb not installed. Using simple keyword search fallback.")

class RAGEngine:
    def __init__(self, kb_path: str = "knowledge_base"):
        self.kb_path = kb_path
        self.collection = None
        self.documents = []
        self.metadatas = []
        
        if CHROMA_AVAILABLE:
            self.client = chromadb.Client()
            self.ef = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
            self.collection = self.client.create_collection(name="policy_docs", embedding_function=self.ef)

    def ingest_documents(self):
        """Reads text files from the KB directory and chunks them."""
        files = glob.glob(os.path.join(self.kb_path, "*.txt"))
        print(f"Found {len(files)} documents in {self.kb_path}")
        
        doc_id = 0
        for file_path in files:
            file_name = os.path.basename(file_path)
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
            
            # Simple chunking by double newlines or sections
            # In a real app, use a recursive character splitter
            chunks = content.split("\n\n")
            
            for chunk in chunks:
                if not chunk.strip():
                    continue
                
                # Extract some metadata if possible (naive parsing)
                page_str = "Unknown"
                if "PAGE:" in chunk:
                    try:
                        page_str = chunk.split("PAGE:")[1].split("\n")[0].strip()
                    except:
                        pass
                
                doc_id += 1
                self.documents.append(chunk)
                self.metadatas.append({"source": file_name, "page": page_str})
                
                if self.collection:
                    self.collection.add(
                        documents=[chunk],
                        metadatas=[{"source": file_name, "page": page_str}],
                        ids=[str(doc_id)]
                    )
        print(f"Ingested {len(self.documents)} chunks.")

    def search(self, query: str, n_results: int = 3) -> List[Dict]:
        """Retrieves relevant chunks."""
        if not self.documents:
            print("No documents ingested.")
            return []

        if self.collection:
            results = self.collection.query(query_texts=[query], n_results=n_results)
            # Flatten results
            output = []
            if results['documents']:
                for i in range(len(results['documents'][0])):
                    output.append({
                        "content": results['documents'][0][i],
                        "metadata": results['metadatas'][0][i]
                    })
            return output
        else:
            # Fallback keyword search
            print("Running fallback keyword search...")
            query_terms = query.lower().split()
            scored_docs = []
            for doc, meta in zip(self.documents, self.metadatas):
                score = sum(1 for term in query_terms if term in doc.lower())
                if score > 0:
                    scored_docs.append({"content": doc, "metadata": meta, "score": score})
            
            # Sort by score
            scored_docs.sort(key=lambda x: x["score"], reverse=True)
            return scored_docs[:n_results]

# Test run
if __name__ == "__main__":
    eng = RAGEngine()
    eng.ingest_documents()
    res = eng.search("water limit")
    print(res)
