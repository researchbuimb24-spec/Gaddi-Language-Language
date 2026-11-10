import urllib.request
import csv
import io

headers = {"User-Agent": "Mozilla/5.0"}

# 1. Inspect 20260925-kumari-gaddi.yaml
url_yaml = "https://raw.githubusercontent.com/moli-mandala/data/main/data/other/forms/20260925-kumari-gaddi.yaml"
try:
    req = urllib.request.Request(url_yaml, headers=headers)
    with urllib.request.urlopen(req, timeout=10) as r:
        print("=== 20260925-kumari-gaddi.yaml ===")
        print(r.read().decode("utf-8"))
except Exception as e:
    print("Error:", e)

# 2. Inspect 20260925-kumari-gaddi.csv
url_csv = "https://raw.githubusercontent.com/moli-mandala/data/main/data/other/forms/20260925-kumari-gaddi.csv"
try:
    req = urllib.request.Request(url_csv, headers=headers)
    with urllib.request.urlopen(req, timeout=10) as r:
        content = r.read().decode("utf-8")
        reader = list(csv.DictReader(io.StringIO(content)))
        print(f"=== 20260925-kumari-gaddi.csv has {len(reader)} rows ===")
        if reader:
            print("Columns:", list(reader[0].keys()))
            print("Sample row:", reader[0])
except Exception as e:
    print("Error:", e)
