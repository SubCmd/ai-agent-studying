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

---

## 연습문제

### 초급
1. M03-E1: pricing.py에 cost(units, price=3)과 main guard를 작성한다. main.py에서 import해 8단위 비용만 출력한다.

``` python
# pricing.py
def cost(units, price=3):
    return units * price

if __name__ == "__main__":
    print(cost(5))

# main.py
from pricing import cost

print(cost(8))
```

2. M03-E2: Path("note.txt")로 안녕하세요를 UTF-8 파일에 쓰고 읽어 출력한다. with를 사용한다.

``` python
from pathlib import Path

path = Path("note.txt")
with path.open("w", encoding="utf-8") as file:
    file.write("안녕하세요! 테스트 노트입니다\n")
with path.open("r", encoding="utf-8") as file:
    text = file.read()
print(text.strip())
```

### 중급
1. M03-E3: parse_units(raw)가 0~9999 ASCII 숫자를 int로 반환하고 그 외 값은 ValueError를 발생시키도록 한다. "0", "9999", "-1", "bad"를 try/except로 확인한다.

``` python

```

2. - M03-E4: {"id": "0001", "units": 20}를 JSON 문자열로 만들고 다시 객체로 변환한다. JSON 문법 오류 "{"를 json.JSONDecodeError로 처리한다.

``` python

```


### 고급
1. M03-E5: validate_row(row)를 작성한다. 정확히 id/units 키를 가진 dict, id는 ASCII 4자리 숫자 문자열, units는 정확한 int 0~9999여야 한다. 올바르면 그대로 반환하고 아니면 ValueError를 발생시킨다. bool과 음수를 포함해 검증한다.
``` python

```

2. - M03-E6: load_rows와 save_rows를 확장한다. 루트 list 및 모든 row를 E5 함수로 검증한다. 저장 전에 검증하고 임시 파일로 저장한다. 누락은 [], 손상과 잘못된 레코드는 예외로 전파한다.
``` python

```
