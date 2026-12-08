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

---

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
from pathlib import Path

path = Path("usage.txt")
with path.open("w", encoding="utf-8") as file:
    file.write("사용량=120\n")
with path.open("r", encoding="utf-8") as file:
    text = file.read()
print(text.strip())
```

> `"사용량=120"`이라는 `.txt` 파일 생성

## 실습 4-B. 빈 폴더에서 만들기

``` python
from pathlib import Path
folder = Path("practice_folder")
print(folder.exists())
folder.mkdir()
print(folder.exists())
```

---

## 실습 5. JSON 문자열 변환과 검증

``` python
import json

raw = '{"id": "0001", "units": 120}'
row = json.loads(raw)
if type(row) is dict and set(row) == {"id", "units"}:
    if type(row["units"]) is int and 0 <= row["units"] <= 9999:
        print(json.dumps(row, ensure_ascii=False, indent=2))

# {
#   "id": "0001",
#   "units": 120
# }
```

---

## 실습 6. 누락 허용, 손상은 전파

``` python
import json
from pathlib import Path

def load_rows(path):
    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        return []
    if type(data) is not list:
        raise ValueError("expected list")
    return data

def save_rows(path, rows):
    temporary = path.with_name(path.name + ".tmp")
    with temporary.open("w", encoding="utf-8") as file:
        json.dump(rows, file, ensure_ascii=False, indent=2, allow_nan=False)
    temporary.replace(path)

path = Path("records.json")
print(load_rows(path))
save_rows(path, [{"id": "0001", "units": 10}])
print(load_rows(path))
```