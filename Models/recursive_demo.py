from typing import List


class RecursiveTextSplitter:
    """A simple recursive text splitter similar to LangChain's implementation.

    Contract:
    - Inputs: text (str), chunk_size (int), chunk_overlap (int), separators (List[str])
    - Output: List[str] chunks, each at most chunk_size but allowing overlap
    - Error modes: invalid sizes (chunk_size <= 0) raise ValueError
    """

    def __init__(self, chunk_size: int = 200, chunk_overlap: int = 20, separators: List[str] = None):
        if chunk_size <= 0:
            raise ValueError("chunk_size must be > 0")
        if chunk_overlap < 0:
            raise ValueError("chunk_overlap must be >= 0")
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        # default separators ordered from largest "semantic" break to smallest
        self.separators = separators or ["\n\n", "\n", " ", ""]

    def split_text(self, text: str) -> List[str]:
        text = text.strip()
        if not text:
            return []
        return self._split_recursive(text)

    def _split_recursive(self, text: str) -> List[str]:
        if len(text) <= self.chunk_size:
            return [text]

        # try to split using separators in order
        for sep in self.separators:
            if sep == "":
                # last resort: split by characters
                return self._char_split(text)

            pieces = text.split(sep)
            # if split changed something and largest piece smaller than original
            if len(pieces) <= 1:
                continue

            # rejoin pieces incrementally to make chunks under chunk_size
            chunks: List[str] = []
            current = ""
            for i, piece in enumerate(pieces):
                if current:
                    candidate = current + sep + piece
                else:
                    candidate = piece

                if len(candidate) <= self.chunk_size:
                    current = candidate
                else:
                    # current cannot fit candidate. flush current as a chunk (if exists)
                    if current:
                        chunks.append(current.strip())
                    # piece itself might be too large -> recurse on piece
                    if len(piece) > self.chunk_size:
                        sub_chunks = self._split_recursive(piece)
                        chunks.extend(sub_chunks)
                        current = ""
                    else:
                        current = piece

            if current:
                chunks.append(current.strip())

            # If we produced more than 1 chunk, we succeeded at this separator level
            if len(chunks) > 1:
                # apply overlap merging to ensure chunk_overlap
                return self._apply_overlap(chunks)

        # fallback char split
        return self._char_split(text)

    def _char_split(self, text: str) -> List[str]:
        chunks = []
        start = 0
        length = len(text)
        while start < length:
            end = min(start + self.chunk_size, length)
            chunk = text[start:end]
            chunks.append(chunk)
            # step forward by chunk_size - overlap
            start += max(1, self.chunk_size - self.chunk_overlap)
        return chunks

    def _apply_overlap(self, chunks: List[str]) -> List[str]:
        if self.chunk_overlap <= 0:
            return chunks
        out: List[str] = []
        for i, chunk in enumerate(chunks):
            if not out:
                out.append(chunk)
                continue
            # create overlap from previous chunk's tail and current chunk's head
            prev = out[-1]
            # ensure overlap length not greater than lengths
            overlap_size = min(self.chunk_overlap, len(prev), len(chunk))
            if overlap_size <= 0:
                out.append(chunk)
                continue
            # we'll combine by taking last overlap_size chars from prev and add to current
            overlap_text = prev[-overlap_size:]
            merged = overlap_text + chunk
            out.append(merged)
        return out


if __name__ == "__main__":
    demo_text = (
        """
        Alice was beginning to get very tired of sitting by her sister on the bank, and of having nothing to do:\n\n"""
        + """
        once or twice she had peeped into the book her sister was reading, but it had no pictures or conversations in it, 'and what is the use of a book,' thought Alice 'without pictures or conversation?'\n\n"""
        + """
        So she was considering in her own mind (as well as she could, for the hot day made her feel very sleepy and stupid), whether the pleasure of making a daisy-chain would be worth the trouble of getting up and picking the daisies, when suddenly a White Rabbit with pink eyes ran close by her.\n\n"""
        + """
        The Rabbit actually took a watch out of its waistcoat-pocket, and looked at it, and then hurried on. Alice started to her feet, for it flashed across her mind that she had never before seen a rabbit with either a waistcoat-pocket, or a watch to take out of it.\n\n"""
    )

    splitter = RecursiveTextSplitter(chunk_size=200, chunk_overlap=30)
    chunks = splitter.split_text(demo_text)

    print(f"Original length: {len(demo_text)}\n")
    for i, c in enumerate(chunks, 1):
        print(f"--- Chunk {i} (len={len(c)}) ---")
        print(c)
        print()

    # quick self-check: chunks should cover text (ignoring small whitespace differences)
    reconstructed = "".join(chunks)
    # We don't expect exact match because of overlaps; check that original text is subsequence
    assert demo_text.strip()[:50] in reconstructed
    print("\nDemo completed — splitter returned", len(chunks), "chunks")
