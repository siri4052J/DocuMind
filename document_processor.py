from dataclasses import dataclass
import re
@dataclass(frozen=True)
class Chunk:
    page: int
    text: str

def chunk_pages(pages, size=120, overlap=30):
    if not 0 <= overlap < size:
        raise ValueError('Invalid chunk overlap')
    result=[]
    for page, text in enumerate(pages, 1):
        words=re.findall(r'\S+', text)
        for start in range(0,len(words),size-overlap):
            result.append(Chunk(page,' '.join(words[start:start+size])))
            if start+size>=len(words): break
    return result

def extract_pdf(raw):
    import fitz
    with fitz.open(stream=raw,filetype='pdf') as doc:
        if doc.needs_pass: raise ValueError('Password-protected PDF is unsupported.')
        if len(doc)>500: raise ValueError('Maximum 500 pages per document.')
        pages=[p.get_text(sort=True) for p in doc]
    if not any(p.strip() for p in pages): raise ValueError('No extractable text. OCR is not supported yet.')
    return pages
