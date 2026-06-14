# ...existing code...
def parse_document(text: str):
    """
    Very small heuristic parser:
    - Metadata lines starting with "Title:" or "Author:"
    - Sections: lines starting with "# " (Markdown) or "Section:" (case-insensitive)
    - Paragraphs: blocks separated by one or more blank lines
    Returns a dict with metadata and a list of sections (each has title + paragraphs).
    """
    import re

    lines = text.splitlines()
    metadata = {}
    sections = []
    current_section = {"title": None, "paragraphs": []}
    buffer = []

    def flush_paragraph():
        nonlocal buffer
        if buffer:
            para = " ".join(l.strip() for l in buffer).strip()
            if para:
                current_section["paragraphs"].append(para)
            buffer = []

    title_re = re.compile(r"^\s*Title:\s*(.+)$", re.IGNORECASE)
    author_re = re.compile(r"^\s*Author:\s*(.+)$", re.IGNORECASE)
    section_md_re = re.compile(r"^\s*#\s*(.+)$")
    section_re = re.compile(r"^\s*Section:\s*(.+)$", re.IGNORECASE)

    for ln in lines:
        if m := title_re.match(ln):
            metadata["title"] = m.group(1).strip()
            continue
        if m := author_re.match(ln):
            metadata["author"] = m.group(1).strip()
            continue
        if m := section_md_re.match(ln) or section_re.match(ln):
            # Start new section
            flush_paragraph()
            if current_section["title"] or current_section["paragraphs"]:
                sections.append(current_section)
            title = (m.group(1) if m else None) or ""
            current_section = {"title": title.strip(), "paragraphs": []}
            continue
        if ln.strip() == "":
            # blank line => paragraph boundary
            flush_paragraph()
            continue
        buffer.append(ln)

    # EOF flush
    flush_paragraph()
    if current_section["title"] or current_section["paragraphs"]:
        sections.append(current_section)

    return {"metadata": metadata, "sections": sections}


# ...existing code...
if __name__ == "__main__":
    sample = """Title: My Notes

Section: Intro
This is the first paragraph.

This is the second paragraph.

Section: Conclusion
Final thought.
"""
    import json

    print(json.dumps(parse_document(sample), indent=2))
