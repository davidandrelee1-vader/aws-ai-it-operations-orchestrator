from pathlib import Path

KNOWLEDGE_BASE = Path(__file__).resolve().parent.parent / "knowledge_base"


def load_documents():
    documents = []

    for file in sorted(KNOWLEDGE_BASE.glob("*.md")):
        documents.append({
            "source": file.name,
            "content": file.read_text(encoding="utf-8-sig")
        })

    return documents


def chunk_documents(documents):
    chunks = []

    for document in documents:
        sections = document["content"].split("\n## ")
        title = sections[0].strip()

        for section in sections[1:]:
            heading, _, content = section.partition("\n")

            if content.strip():
                chunks.append({
                    "source": document["source"],
                    "section": heading.strip(),
                    "text": f"{title}\n## {section.strip()}"
                })

    return chunks