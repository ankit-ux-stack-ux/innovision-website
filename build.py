"""Build index.html from src.html by inlining the Innovision wordmark SVG."""
from pathlib import Path

root = Path(__file__).parent
svg = (root / "assets/innovision-wordmark.svg").read_text().strip()
svg = svg.replace('role="img" aria-label="Innovision"', 'aria-hidden="true"')
html = (root / "src.html").read_text().replace("{{WORDMARK}}", svg)
(root / "index.html").write_text(html)
print("built")
