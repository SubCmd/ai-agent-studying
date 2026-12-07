original = [{"units": 10}]
new = [row.copy() for row in original]
new[0]["units"] = 50
print(original, new)