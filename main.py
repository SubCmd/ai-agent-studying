import json

raw = '{"id": "0001", "units": 120}'
row = json.loads(raw)
if type(row) is dict and set(row) == {"id", "units"}:
    if type(row["units"]) is int and 0 <= row["units"] <= 9999:
        print(json.dumps(row, ensure_ascii=False, indent=2))