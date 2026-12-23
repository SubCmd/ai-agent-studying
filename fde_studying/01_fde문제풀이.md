## 1. python
``` python
names = ["민수", "지영", "현우", "서연"]
scores = [82, 95, 77, 88]

rankings = sorted(zip(names, scores), key=lambda x: x[1], reverse=True)

for rank, (name, score) in enumerate(rankings, start=1):
    print(f"{rank}위 {name} {score}")
```

