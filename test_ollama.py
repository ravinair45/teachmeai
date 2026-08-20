from langchain_ollama import OllamaEmbeddings

embeddings = OllamaEmbeddings(model="nomic-embed-text")

vector = embeddings.embed_query("What is photosynthesis?")

print(f"Embedding size: {len(vector)}")
print(vector[:10])