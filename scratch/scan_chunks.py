import urllib.request
import re

chunks = [
    '_app/immutable/entry/start.BkcKPGCX.js',
    '_app/immutable/chunks/-H8rckMA.js',
    '_app/immutable/chunks/BdwNm6B1.js',
    '_app/immutable/chunks/B1RPT4G_.js',
    '_app/immutable/chunks/-UyI9lYi.js',
    '_app/immutable/chunks/DQk1f7_C.js',
    '_app/immutable/entry/app.CazaH237.js',
    '_app/immutable/chunks/Dp1pzeXC.js',
    '_app/immutable/chunks/Bzak7iHL.js',
    '_app/immutable/chunks/DSpagJk3.js',
    '_app/immutable/chunks/CYbJvjYb.js',
    '_app/immutable/chunks/B_JSC_SY.js',
    '_app/immutable/nodes/0.BjoUE0N-.js',
    '_app/immutable/chunks/DfHzSX7l.js'
]

base_url = "https://aryaman.io/jambu/"
for ch in chunks:
    full_url = base_url + ch
    try:
        req = urllib.request.Request(full_url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=10) as r:
            js = r.read().decode("utf-8")
            # Look for file URLs (.parquet, .db, .duckdb, .json, .csv)
            files = re.findall(r'["\']([^"\']+\.(?:parquet|db|duckdb|csv|json))["\']', js)
            if files:
                print(f"Files in {ch}: {files}")
            # Look for https://
            https_urls = re.findall(r'https://[^"\'\s]+', js)
            if https_urls:
                print(f"URLs in {ch}: {https_urls}")
    except Exception as e:
        print(f"Error {ch}: {e}")
