def get_code_chunks(code: str) -> list[str]:
    chunks=[]
    current=[]
    for line in code.splitlines():
        if line.startswith("def ") or line.startswith("class "):
            if current:
                chunks.append("\n".join(current))
                current=[]
        current.append(line)
    if current:
        chunks.append("\n".join(current))
    return chunks
