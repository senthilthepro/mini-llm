# all-MiniLM-L6-v2 Embedding Model

This repository contains the **all-MiniLM-L6-v2** sentence-transformers model from Hugging Face.

## Model Information

- **Model Name**: sentence-transformers/all-MiniLM-L6-v2
- **Source**: [Hugging Face](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)
- **Size**: ~88 MB (uncompressed)
- **Purpose**: Sentence embeddings for semantic similarity tasks

## Files Included

The model is split into multiple parts to comply with GitHub's file size limits:
- `all-MiniLM-L6-v2-split.z01` (20 MB)
- `all-MiniLM-L6-v2-split.z02` (20 MB)
- `all-MiniLM-L6-v2-split.z03` (20 MB)
- `all-MiniLM-L6-v2-split.zip` (20 MB)

## Installation & Usage

### Prerequisites
```bash
pip install sentence-transformers
```

### Step 1: Download all parts

Download ALL the split files:
- `all-MiniLM-L6-v2-split.z01`
- `all-MiniLM-L6-v2-split.z02`
- `all-MiniLM-L6-v2-split.z03`
- `all-MiniLM-L6-v2-split.zip`

Make sure all parts are in the same directory.

### Step 2: Extract the model

Simply unzip the main file - it will automatically use all parts:

```bash
unzip all-MiniLM-L6-v2-split.zip
```

This will extract the complete model to the `all-MiniLM-L6-v2/` directory.

### Step 3: Use the model

```python
from sentence_transformers import SentenceTransformer

# Load from local directory
model = SentenceTransformer('./all-MiniLM-L6-v2')

# Use the model
sentences = ['This is an example sentence', 'Each sentence is converted']
embeddings = model.encode(sentences)
print(embeddings)
```

## Alternative: Download from Hugging Face directly

If you have network access to Hugging Face:

```python
from sentence_transformers import SentenceTransformer

# This will download from Hugging Face
model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')

sentences = ['This is an example sentence', 'Each sentence is converted']
embeddings = model.encode(sentences)
print(embeddings)
```

## Use Cases

- Semantic search
- Clustering
- Information retrieval
- Sentence similarity comparison
- Text classification

## Model Details

This is a sentence-transformers model that maps sentences & paragraphs to a 384-dimensional dense vector space and can be used for tasks like clustering or semantic search.

## Troubleshooting

### Error: "cannot find zipfile directory"
Make sure ALL parts (.z01, .z02, .z03, and .zip) are in the same directory before extracting.

### Error: "unsupported compression method"
You may need a newer version of unzip. Try:
```bash
# macOS
brew install zip

# Linux
sudo apt-get install zip unzip
```

Alternatively, use Python:
```python
import zipfile
with zipfile.ZipFile('all-MiniLM-L6-v2-split.zip', 'r') as zip_ref:
    zip_ref.extractall('.')
```

## License

The model is available under the Apache License 2.0.

## Original Model Card

For more details about the model's performance, training data, and technical specifications, please refer to the original model card on [Hugging Face](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2).

## Network Restriction Note

This repository was created to provide offline access to the model for environments where direct access to Hugging Face is restricted. The model is split into multiple parts to comply with GitHub's 25MB file size limit.

---

**Created**: January 2026
