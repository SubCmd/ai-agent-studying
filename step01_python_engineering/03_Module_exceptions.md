## 실습 1. 표준 라이브러리와 깊은 복사

```python
import math
from copy import deepcopy

print(math.sqrt(81))
original = [{"units": [10]}]
cloned = deepcopy(original)
cloned[0]["units"].append(20)
print(original)
print(cloned)

# 9.0
# [{'units': [10]}]
# [{'units': [10, 20]}]
```

---

## 실습 2-A. import 가능한 계산 모듈

```python
# 기능 모듈
def calculate_cost(units, price=3):
    return units * price

# 실행 모듈
if __name__ == "__main__":
    print(calculate_cost(5))

# 기능 모듈과 실행 모듈을 나누는 이유?
# 1. 기능을 독립적으로 나누기
# 2. 재사용 가능
# 3. 기능과 프로그램 실행을 분리
# 4. 테스트 용이성
```

## 실습 2-B. 다른 모듈 사용 

```python
from pricing import calculate_cost

print(calculate_cost(20))
```

## 실습 3. 변환과 범위 검등

```python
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

# ok: 120
# checked
# error: invalid units
# checked
# error: invalid units
# checked
```

---

## 실습 4. 텍스트 입출력과 자동 닫기 

```python

```