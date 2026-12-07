## 실습 1. 계산 함수와 반환값

```python
def calculate_cost(units, price=3):
    cost = units * price
    return cost

first = calculate_cost(10)
second = calculate_cost(10, price=5)
print(first)
print(second)

# 30
# 50
```

## 실습 2. 지역 이름과 전역 이름

```python
total = 100

def add_units(value):
    total = value + 10
    return total

result = add_units(5)
print(result)
print(total)

# 15
# 100
```

## 실습 3. 리스트와 튜플 반환

```python
def summarize(values):
    total = 0
    for value in values:
        total += value
    return total, len(values)

units = [10, 20, 30]
units.append(40)
amount, count = summarize(units)
print(amount, count)
print(units[1:3])
print(units[-1])

# 100 4
# [20, 30]
# [40]
```

## 실습 4. 고객별 사용량 누적

``` python
records = [("0001", 10), ("0002", 20), ("0001", 30)]
by_customer = {}
seen = set()
for customer_id, units in records:
    by_customer[customer_id] = by_customer.get(customer_id, 0) + units
    seen.add(customer_id)
for customer_id, total in by_customer.items():
    print(customer_id, total)
print(len(seen))

# 0001 40
# 0002 20
# 2
```

## 실습 5. 정렬과 필터

``` python
def score(record):
    return record[1]

records = [("A", 10), ("B", 40), ("C", 20)]
filtered = [record for record in records if record[1] >= 20]
ordered = sorted(filtered, key=score, reverse=True)
for rank, record in enumerate(ordered):
    print(rank + 1, record[0], record[1])
print(records)

# 1 B 20
# 2 C 20
# [('A', 10), ('B', 40), ('C', 20)]
```

## 실습 6. 얕은 복사와 중첩 참조

``` python
original = [{"units": 10}]
alias = original
shallow = original.copy()
print(alias is original)
print(shallow is original)

shallow[0]["units"] = 99
print(original)

independent = [row.copy() for row in original]
independent[0]["units"] = 5
print(original)
print(independent)

# True
# False

# [("units": 99)]
# [("units": 99)]
# [("units": 5)]
```

## 실습 7. 안전한 기본값

``` python
def collect(value, items=None):
    if items is None:
        items = []
    items.append(value)
    return items

print(collect(10))
print(collect(20))

# [10]
# [20]
```

## 실습 8. 위치 인자와 키워드 인자 전달

``` python
def report(*values, **options):
    total = sum(values)
    label = options.get("label", "total")
    return f"{label}={total}"

units = [10, 20]
settings = {"label": "usage"}
print(report(*units, **settings))

# usage = 30

# *values : 여러 개의 위치 인자를 튜플로 받음
# **options : 여러 개의 키워드 인자를 딕셔너리로 받음
```

---

## 실무 활용 및 안티패턴

| 상황 | 권장 방식 | 피해야 할 방식 |
| ---- | -------- | ------------- |
| 단순 순차 기록 | list | 키를 억지로 만들기 |
| 고정된 묶음 | tuple | 의미가 불명확한 긴 튜플 |
| ID별 조회·집계 | dict | 모든 조회에서 반복 검색 |
| 중복 제거 | set | 출력 순서 보장 가정 |
| 테스트할 계산 | 반환값이 있는 함수 | 함수 내부 print에 의존 |
| 중첩 데이터 전달 | 복사·변경 계약 명시 | 대입을 복사라고 착각 |

- Ai Agent에서는 메시지 목록(list), 도구 인자(dict), 중복 요청 ID(set), 상태 갱신 함수가 자주 사용됨.

---

## 연습문제

### 초급
1. M02-E1: calculate_cost(units, price=3)을 작성한다. 7과 7, price=5의 결과를 출력한다. print와 return의 차이를 설명한다.

``` python
def calculate_cost(units, price=3):
    cost = units * price
    return cost

print(calculate_cost(7))
print(calculate_cost(7, 5))

# 21
# 35
# return는 실질적인 값을 반환함. (결과값 반환)
# print는 눈으로 확인하는 용도 (화면에 글자가 나오는 용도)
```

2. - M02-E2: [3, 5, 8]에 13을 추가하고 마지막 항목을 pop한다. 원래 리스트, 제거 값, 합계를 출력한다.

``` python
values = [3, 5, 8]
values.append(13)
removed = values.pop()

print(f"원래 리스트 : {values}")
print(f"제거 값 : {removed}")
print(f"합계 : {sum(values)}")

# 원래 리스트 : [3, 5, 8]
# 제거 값 : 13
# 합계 : 16
```

### 중급
1. M02-E3: summarize(values)가 (합계, 건수, 최대값)을 반환하게 한다. 빈 목록의 최대값은 None이다. [10, 0, 20]과 []를 확인한다.

``` python
def summarize(values):
    largest = None
    if values:
        largest = max(values)
    return sum(values), len(values), largest

print(summarize([10, 0, 20]))
print(summarize([]))

# (30,3,20)
# (0,0,None)
```

2. M02-E4: [("A", 2), ("B", 3), ("A", 4)]를 고객별 합계 딕셔너리와 고유 고객 수로 변환하는 함수를 작성한다.

``` python
def aggregate(records):
    totals = {}
    for customer_id, units in records:
        totals[customer_id] = totals.get(customer_id, 0) + units
    return totals, len(totals)

print(aggregate([("A", 2), ("B", 3), ("A", 4)]))

# ({'A': 6, 'B': 3}, 2)
```

### 고급
1. M02-E5: [{"id": "A", "units": 1}, {"id": "B", "units": 5}]에서 각 딕셔너리를 복사하고 복사본에만 사용량 3을 더한다. 원본이 그대로인지 출력으로 검증한다.

``` python
original = [{"id": "A", "units": 1}, {"id": "B", "units": 5}]
cloned = [row.copy() for row in original]
for row in cloned:
    row["units"] += 3
print(original)
print(cloned)

# [{'id': 'A', 'units': 1}, {'id': 'B', 'units': 5}]
# [{'id': 'A', 'units': 4}, {'id': 'B', 'units': 8}]
```

2. M02-E6: 고객별 사용량 튜플 리스트를 받아 10 이상만 필터링한 뒤 내림차순 정렬한다. 정렬 기준 함수와 컴프리헨션을 사용한다. 입력 [("A", 10), ("B", 5), ("C", 20)] → [("C", 20), ("A", 10)].

``` python
def score(record):
    return record[1]

def select(records):
    selected = [record for record in records if record[1] >= 10]
    return sorted(selected, key=score, reverse=True)

print(select([("A", 10), ("B", 5), ("C", 20)]))
```


### 디버깅 문제

1. M01-D1: 입력 10을 넣었을 때 왜 오류가 나는가? 고쳐서 정상 출력 15를 만든다(형식 검증 포함).

``` python
def add(value, items=[]):
    items.append(value)
    return items

first = add(10)
second = add(20)
print(first, second)
```

``` python
def add(value, items=None):
    if items is None:
        items = []
    items.append(value)
    return items

first = add(10)
second = add(20)
print(first, second)
```

2. M02-D2: 복사본 수정 후 원본까지 변경된다. 이 데이터 구조에 맞는 복사를 구현한다.

``` python
original = [{"units": 10}]
new = original.copy()
new[0]["units"] = 50
print(original)
```

``` python
original = [{"units": 10}]
new = [row.copy() for row in original]
new[0]["units"] = 50
print(original, new)
```

### 실무미션