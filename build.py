#!/usr/bin/env python3
"""Build the standalone index.html from src/page.html.

src/page.html is the single source: it is published as-is to claude.ai (where it
uses Claude), and wrapped here into a full HTML document that runs in any
browser (where it uses each person's own Groq key).
"""
from pathlib import Path

root = Path(__file__).parent
page = (root / "src" / "page.html").read_text(encoding="utf-8")
doc = (
    "<!doctype html>\n<html lang=\"en\">\n<head>\n"
    "<meta charset=\"utf-8\">\n"
    "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1,viewport-fit=cover\">\n"
    "<link rel=\"icon\" href=\"app-icon.svg\" type=\"image/svg+xml\">\n"
    "<style>*,*::before,*::after{box-sizing:border-box}</style>\n"
    "</head>\n<body>\n" + page + "\n</body>\n</html>\n"
)
(root / "index.html").write_text(doc, encoding="utf-8")
print("Built index.html")
