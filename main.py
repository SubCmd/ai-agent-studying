def report(*values, **options):
    total = sum(values)
    label = options.get("label", "total")
    return f"{label}={total}"

units = [10, 20]
settings = {"label", "usage"}
print(report(*units, **settings))

# usage = 30

# *values : 여러 개의 위치 인자를 튜플로 받음
# **options : 여러 개의 키워드 인자를 딕셔너리로 받음