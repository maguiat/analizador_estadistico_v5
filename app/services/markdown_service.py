
import markdown
from bs4 import BeautifulSoup

def render_markdown_with_index(md_text: str):
    """Renderiza markdown a HTML y construye un índice de h1, h2, h3."""
    html = markdown.markdown(md_text, extensions=['extra', 'toc'])
    soup = BeautifulSoup(html, 'html.parser')
    index = []
    for h in soup.find_all(['h1', 'h2', 'h3']):
        anchor = h.text.replace(' ', '-').lower()
        h['id'] = anchor
        index.append((h.name, h.text, anchor))
    return str(soup), index
