``` python
# 1번 문제
products = ["토너", "세럼", "향수", "크림"]

for product in products:
    print(product)
```

``` python
# 2번 문제
products = [
    {"name": "토너", "price": 15000},
    {"name": "세럼", "price": 32000},
    {"name": "향수", "price": 150000},
]

for product in products:
    print(f"{product['name']}: {product['price']}원")
```

``` python
# 3번 문제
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
# 4번 문제
scores = [0.92, 0.35, 0.81, 0.67, 0.95, 0.42]
result = []

for score in scores:
    if score >= 0.8:
        result.append(score)

print(result)scores = [0.92, 0.35, 0.81, 0.67, 0.95, 0.42]
result = []

for score in scores:
    if score >= 0.8:
        result.append(score)

print(result)
```

``` python
# 5번 문제

```

``` python
# 6번 문제

```

``` python
# 7번 문제

```

``` python
# 8번 문제

```