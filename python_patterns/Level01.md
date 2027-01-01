``` python
# 1-1번 문제
products = ["토너", "세럼", "향수", "크림"]

for product in products:
    print(product)
```

``` python
# 1-2번 문제
products = [
    {"name": "토너", "price": 15000},
    {"name": "세럼", "price": 32000},
    {"name": "향수", "price": 150000},
]

for product in products:
    print(f"{product['name']}: {product['price']}원")
```

``` python
# 1-3번 문제
agents = [
    {"name": "Research Agent", "tools": ["search", "RAG"]},
    {"name": "Marketing Agent", "tools": ["analytics", "generate"]},
    {"name": "Beauty Agent", "tools": ["recommend", "review"]},
]

for agent in agents:
    for tool in agent["tools"]:
        print(f"{agent['name']}: {tool}")
```

``` python
# 2-1번 문제
scores = [0.92, 0.35, 0.81, 0.67, 0.95, 0.42]
result = []

for score in scores:
    if score >= 0.8:
        result.append(score)

print(result)
```

``` python
# 2-2번 문제
documents = [
    {"title": "Python", "score": 0.92},
    {"title": "Boxing", "score": 0.35},
    {"title": "RAG", "score": 0.87},
    {"title": "MCP", "score": 0.79},
    {"title": "Travel", "score": 0.21},
]
result = []

for doc in documents:
    if doc["score"] >= 0.8:
        result.append(doc["title"])

print(result)
```

``` python
# 2-3번 문제
campaigns = [
    {"name": "A", "ctr": 3.2, "roas": 350},
    {"name": "B", "ctr": 1.5, "roas": 420},
    {"name": "C", "ctr": 4.1, "roas": 280},
    {"name": "D", "ctr": 2.8, "roas": 510},
    {"name": "E", "ctr": 2.0},
    {"name": "F", "ctr": 3.5, "roas": 400},
]

result = []

for cam in campaigns:
    name = cam.get("name")
    ctr = cam.get("ctr")
    roas = cam.get("roas")

    if name is None or ctr is None or roas is None:
        continue

    if ctr >= 2.5 and roas >= 300:
        result.append(name)

print(result)
```

``` python
# 3-1번 문제
prices = [10000, 20000, 35000, 50000]

result = []

for price in prices:
    result.append(price * 0.8)

print(result)
```

``` python
# 3-2번 문제
documents = [
    {"title": "Python", "score": 0.92},
    {"title": "RAG", "score": 0.81},
    {"title": "MCP", "score": 0.75},
]

result = []

for doc in documents:
    result.append({"title": doc["title"], "score": doc["score"] * 100})


print(result)
```

``` python
# 3-3번 문제
logs = [
    {"tool": " SEARCH ", "duration": 1200},
    {"tool": "RAG", "duration": 2500},
    {"tool": " Generate ", "duration": 3100},
]

result = []

for log in logs:
    result.append(
        {"tool": log["tool"].strip().lower(), "seconds": log["duration"] / 1000}
    )

print(result)
```

``` python
# 4-1번 문제
costs = [120, 250, 80, 400, 150]

total = 0

for cost in costs:
    total += cost

print(total)
```

``` python
# 4-2번 문제
requests = [
    {"input_tokens": 100, "output_tokens": 200},
    {"input_tokens": 300, "output_tokens": 150},
    {"input_tokens": 250, "output_tokens": 400},
]

total_input = 0
total_output = 0

for req in requests:
    total_input += req["input_tokens"]
    total_output += req["output_tokens"]

    result = {
        "input_tokens": total_input,
        "output_tokens": total_output,
        "total_tokens": total_input + total_output,
    }

print(result)
```

``` python
# 4-3번 문제
campaigns = [
    {"name": "A", "spend": 10000, "revenue": 35000},
    {"name": "B", "spend": 20000, "revenue": 50000},
    {"name": "C", "spend": 15000, "revenue": 45000},
    {"name": "D", "spend": 5000, "revenue": 0},
]

total_spend = 0
total_revenue = 0


for cam in campaigns:
    total_spend += cam["spend"]
    total_revenue += cam["revenue"]
    roas = (total_revenue / total_spend * 100) if total_spend > 0 else 0
    profit = total_revenue - total_spend

result = {
    "total_spend": total_spend,
    "total_revenue": total_revenue,
    "roas": roas,
    "profit": profit,
}

print(result)
```

``` python
# 5-1번 문제
keywords = ["AI", "Python", "AI", "RAG", "Python", "AI", "MCP"]

result = {}

for word in keywords:
    result[word] = result.get(word, 0) + 1

print(result)
```

``` python
# 5-2번 문제

```

``` python
# 5-3번 문제

```