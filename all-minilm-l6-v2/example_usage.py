"""
Example usage of the all-MiniLM-L6-v2 model
"""
from sentence_transformers import SentenceTransformer
import numpy as np

# Load the model from local directory
# Make sure to extract all-MiniLM-L6-v2.zip first!
model = SentenceTransformer('./all-MiniLM-L6-v2')

# Example sentences
sentences = [
    'This is an example sentence',
    'Each sentence is converted to a vector',
    'Machine learning is fascinating',
    'I love artificial intelligence'
]

# Generate embeddings
print("Generating embeddings...")
embeddings = model.encode(sentences)

print(f"\nEmbedding shape: {embeddings.shape}")
print(f"Embedding dimension: {embeddings.shape[1]}")

# Calculate similarity between first two sentences
from sklearn.metrics.pairwise import cosine_similarity

similarity_matrix = cosine_similarity(embeddings)

print("\nSimilarity Matrix:")
print(similarity_matrix)

print("\nSimilarity between sentences:")
for i in range(len(sentences)):
    for j in range(i + 1, len(sentences)):
        similarity = similarity_matrix[i][j]
        print(f"'{sentences[i]}' <-> '{sentences[j]}'")
        print(f"  Similarity: {similarity:.4f}\n")
