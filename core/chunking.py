from typing import List
import tiktoken
from core.config import settings


def get_tokenizer():
    """
    Returns the tokenizer based on specified encoding in config.
    Default: cl100k_base (works with GPT-3.5/4 embeddings)
    """
    return tiktoken.get_encoding(settings.tiktoken_encoding)


def chunk_text(
    text: str,
    max_tokens: int = None,
    overlap_tokens: int = None,
) -> List[str]:
    """
    Splits text into overlapping token chunks.

    Args:
        text: The input string to split
        max_tokens: max tokens in each chunk
        overlap_tokens: number of overlapping tokens between chunks

    Returns:
        list of chunked text strings
    """
    if max_tokens is None:
        max_tokens = settings.max_tokens

    if overlap_tokens is None:
        overlap_tokens = settings.overlap_tokens

    encoding = get_tokenizer()
    tokens = encoding.encode(text)
    total_tokens = len(tokens)

    if total_tokens == 0:
        return []

    chunks = []
    step = max_tokens - overlap_tokens

    for start in range(0, total_tokens, step):
        end = min(start + max_tokens, total_tokens)
        chunk_tokens = tokens[start:end]
        chunk_text = encoding.decode(chunk_tokens)
        chunks.append(chunk_text)

        if end >= total_tokens:
            break

    return chunks
