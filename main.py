def parse_units(raw):
    if not (raw.isascii() and raw.isdecimal() and len(raw) <= 4):
        raise ValueError("invalid units")
    return int(raw)

for raw in ["120", "bad", "99999"]:
    try:
        units = parse_units(raw)
    except ValueError as error:
        print(f"error: {error}")
    else:
        print(f"ok: {units}")
    finally:
        print("checked")