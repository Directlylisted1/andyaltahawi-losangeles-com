# -*- coding: utf-8 -*-
"""One-time: parse the 417-term keyword taxonomy out of the WP theme into keywords.py."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = r"C:\andyaltahawi-losangeles.com\altahawi-losangeles\inc\seo-keywords.php"

with open(SRC, encoding="utf-8") as f:
    php = f.read()

body = php.split("function aa_la_keywords", 1)[1]
terms = [re.sub(r"\\(['\\])", r"\1", m) for m in re.findall(r"'((?:[^'\\]|\\.)*)'", body)]
assert len(terms) > 400, len(terms)

with open(os.path.join(HERE, "keywords.py"), "w", encoding="utf-8", newline="\n") as f:
    f.write("# -*- coding: utf-8 -*-\n# Verbatim keyword taxonomy from the WP theme inc/seo-keywords.php (background metadata only).\nKEYWORDS = [\n")
    for t in terms:
        f.write("    %r,\n" % t)
    f.write("]\n")
print("wrote keywords.py with", len(terms), "terms")
