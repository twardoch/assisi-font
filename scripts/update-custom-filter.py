import requests

# This script downloads the standard Google Fonts Latin character set filter list.
# A filter list tells FontBakery which glyphs it must check for completeness.

GF_Latin_All = "https://github.com/googlefonts/glyphsets/raw/main/GF_glyphsets/Latin/glyphs/CustomFilter_GF_Latin.plist"
dest = "sources/CustomFilter_GF_Latin_All.plist"

r = requests.get(GF_Latin_All)
with open(dest, "wb") as f:
    f.write(r.content)
