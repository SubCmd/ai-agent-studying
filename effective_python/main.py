names = ["민수", "지영", "현우", "서연"]
scores = [82, 95, 77, 88]

sort_score = sorted(zip(names, scores), key=lambda x: x[1], reverse=True)

for idx, (name, score) in enumerate(sort_score, start=1):
    print(f"{idx}순위 {name} {score}")
