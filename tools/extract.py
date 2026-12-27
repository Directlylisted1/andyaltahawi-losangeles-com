# -*- coding: utf-8 -*-
"""One-time extraction of verbatim page bodies from the WP theme heredocs."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = r"C:\andyaltahawi-losangeles.com\altahawi-losangeles\inc\page-content.php"

with open(SRC, encoding="utf-8") as f:
    php = f.read()

for slug in ("gallery", "sec-comments"):
    m = re.search(r"\$pages\['%s'\].*?<<<'HTML'\n(.*?)\nHTML" % slug, php, re.S)
    assert m, slug
    body = m.group(1).replace("/wp-content/themes/altahawi-losangeles/assets/img/", "/img/")
    with open(os.path.join(HERE, "content", slug + ".html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(body + "\n")
    print("extracted", slug, len(body), "chars")
