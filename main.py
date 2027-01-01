tasks = [
    {"id": 1, "status": "success"},
    {"id": 2, "status": "failed"},
    {"id": 3, "status": "success"},
    {"id": 4, "status": "pending"},
    {"id": 5, "status": "failed"},
    {"id": 6, "status": "success"},
]

result = {}

for task in tasks:
    result = task.get("status")
    if result is None:
        continue
    result[task] = result.get(task, 0) + 1

print(result)
