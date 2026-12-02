
"""Load and split application knowledge documents into chunks."""

from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[3]
KNOWLEDGE_DIR = PROJECT_ROOT / "knowledge"

CHUNK_SIZE = 500
CHUNK_OVERLAP = 50


def load_markdown_documents() -> list[dict]:
    """Load all Markdown documents from the knowledge directory."""

    documents = []

    for file_path in sorted(KNOWLEDGE_DIR.glob("*.md")):
        content = file_path.read_text(encoding="utf-8").strip()

        if content:
            documents.append({
                "source_file": file_path.name,
                "content": content,
            })

    return documents


def split_into_chunks(
    content: str,
    chunk_size: int = CHUNK_SIZE,
    overlap: int = CHUNK_OVERLAP,
) -> list[str]:
    """Split document text into overlapping character-based chunks."""

    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Overlap must be between zero and chunk size.")

    content = content.strip()

    if not content:
        return []

    chunks = []
    start = 0

    while start < len(content):
        end = min(start + chunk_size, len(content))

        if end < len(content):
            boundary = content.rfind(" ", start, end)
            if boundary > start:
                end = boundary

        chunk = content[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end >= len(content):
            break

        start = end - overlap

    return chunks


def prepare_knowledge_chunks() -> list[dict]:
    """Load documents and prepare chunks with source information."""

    prepared_chunks = []

    for document in load_markdown_documents():
        chunks = split_into_chunks(document["content"])

        for index, chunk in enumerate(chunks):
            prepared_chunks.append({
                "source_file": document["source_file"],
                "chunk_index": index,
                "content": chunk,
            })

    return prepared_chunks
