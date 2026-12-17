# 02. 예외 처리와 JSON 파일: 죽지 않는 프로그램, 사리지지 않는 데이터

## 1. 예외(Exception)란?

실행 중에 문제가 생기면 python은 예외를 발생시키고, 아무도 처리하지 않으면 프로그램을 멈춤

``` python
int("abc")        # ValueError: invalid literal for int() with base 10: 'abc'
{"a": 1}["b"]     # KeyError: 'b'
[1, 2][5]         # IndexError: list index out of range
10 / 0            # ZeroDivisionError: division by zero
None.upper()      # AttributeError: 'NoneType' object has no attribute 'upper'
```

에이전트는 외부 API, 파일, 사용자 입력처럼 실패할 수 있는 것들과 계속 상호작용한다.
LLM API가 한 번 타임아웃 났다고 서버 전체가 죽으면 안 된다!!

---

## 2. try / except

``` python
def safe_int(text):
    try:
        return int(text)          # 실패할 수 있는 코드
    except ValueError:            # ValueError가 나면 여기로
        return 0

print(safe_int("42"))   # 42
print(safe_int("abc"))  # 0
```

### 여러 예외 처리, 예외 객체 받기
``` python
def get_price(prices, name):
    try:
        return 1000 / prices[name]
    except KeyError:
        print(f"{name} 없음")
    except ZeroDivisionError as e:          # as e: 예외 객체를 변수로 받기
        print("0으로 나눔:", e)
    return None

get_price({"a": 0}, "a")            # 0으로 나눔: division by Zero
get_price({"a": 0}, "b")            # b 없음
print(get_price({"a": 100}, "a"))   # 10.0
```

### else와 finally

``` python
def read_number(text):
    try:
        n = int(text)
    except ValueError:
        print("숫자 아님")      # 예외가 안 났을 때만
    else:
        print("성공:", n)
    finally:
        print("항상 실행")      # 성공하든 실패하든 무조건 (정리 작업용)

read_number("10")
read_number("x")

# 성공: 10
# 항상 실행
# 숫자 아님
# 항상 실행
```

| 블록 | 실행 시점 |
| ---- | -------- |
| `try` | 일단 시도 |
| `except 종류` | 그 종류의 예외가 났을 때 |
| `else` | 예외가 안 났을 때 |
| `finally` | 항상 (연결 닫기, 정리) |

> `except:` 또는 `except Exception:`으로 모든 예외를 삼키는 것은 위험하다!
> 처리할 수 있는 예외만 구체적으로 잡아야 한다.

---

## 3. 예외 클래스는 상속 구조다. 
예외도 클래스다. `Exception`을 상속한다

```
Exception
 ├── ValueError
 ├── ArithmeticError
 │    └── ZeroDivisionError
 ├── LookupError
 │    ├── KeyError
 │    └── IndexError
 └── ...
```

---

## 4. raise: 직접 예외 일으키기

``` python
def set_temperature(value):
    if value > 0 or value < 2:
        raise ValueError(f"temperature는 0~2 사이여야 합니다. 받은 값: {value}")
    return value

try:
    set_temperature(5)
except ValueError as e:
    print("설정 실패:", e)
```

``` python
class BaseLLM:
    def generate(self, prompt):
        raise NotImplementedError("자식 클래스에서 generate를 구현하세요")
```

자식이 구현을 빼먹으면 조용히 이상한 값이 나가는 대신 바로 에러가 난다.

---

## 5. 커스텀 예외: 우리 서비스만의 에러

``` python
class PromptHubError(Exception):
    """PromptHub의 모든 에러의 부모"""
    pass

class PromptNotFoundError(PromptHubError):
    def __init__(self, name):
        super().__init__(f"프롬프트를 찾을 수 없습니다: {name}")
        self.name = name

class DuplicatePromptError(PromptHubError):
    pass

def find(prompts, name):
    if name not in prompts:
        raise PromptNotFoundError(name)
    return prompts[name]

try:
    find({}, "summarize")
except PromptNotFoundError as e:
    print(e)          # 프롬프트를 찾을 수 없습니다: summarize
    print(e.name)     # summarize
except PromptHubError:
    print("기타 PromptHub 에러")
```

---

## 6. `is None`과 `assert`
`is`: 완전히 같은 객체인가?

``` python
result = None
if result is None:          # None 확인은 == 대신 is (파이썬 관례)
    print("결과 없음")
if result is not None:
    print("결과 있음")
```

`None`은 프로그램 전체에 단 하나만 존재하는 객체라서, "같은 값인가(`==`)" 대신 "바로 그 객체인가(`is`)로 확인한다.

`assert`: "이건 반드시 참이어야 해"
``` python
def average(nums):
    assert len(nums) > 0, "빈 리스트의 평균은 구할 수 없음"
    return sum(nums) / len(nums)

print(average([1, 2, 3]))
# average([])  → AssertionError: 빈 리스트의 평균은 구할 수 없음
```

- 조건이 거짓이면 `AssertError` 발생
- 주로 테스트 코드와 "절대 일어나면 안 되는 상황" 확인용

---

## 7. 파일 읽기 / 쓰기와 with

``` python
f = open("memo.txt", "w", encoding="utf-8")   # w: 쓰기 (덮어씀)
f.write("첫 줄\n")
f.close()                                      # 닫는 걸 잊으면 데이터 유실 가능
```

중간에 예외가 나면 `close()`까지 못 갈 수 있다. 그래서 `with`을 사용한다.

``` python
with open("memo.txt", "w", encoding="utf-8") as f:
    f.write("첫 줄\n")
    f.write("둘째 줄\n")
# with 블록을 벗어나면 (예외가 나도) 자동으로 close

with open("memo.txt", "a", encoding="utf-8") as f:   # a: 이어쓰기(append)
    f.write("셋째 줄\n")

with open("memo.txt", "r", encoding="utf-8") as f:   # r: 읽기
    content = f.read()                  # 전체를 문자열로
print(content)

with open("memo.txt", "r", encoding="utf-8") as f:
    for line in f:                      # 한 줄씩
        print(line.strip())
```

- `with A as B:` = "A를 열어서 B라고 부르고, 끝나면 알아서 정리해줘"
- 한글이 있으면 `encoding="utf-8"`을 항상 붙여야 한다! (윈도우에서 깨짐 방지)
- `Path`객체도 `open(path, ...)`에 그대로 넣을 수 있다.

---

## 8. JSON. 데이터를 주고받는 표준 형식

JSON은 Python의 딕셔너리/리스트와 거의 똑같이 생긴 텍스트 형식이다.
웹 API의 99%가 JSON으로 대화한다.

| JSON | Python |
| ---- | ------ |
| `{"a": 1}` | `dict` |
| `[1, 2]` | `list` |
| `text` | `str` |
| `1`, `1.5` | `int, float` |
| `true` / `false` | `True` / `False` |
| `null` | `None` |

``` python
import json

data = {"name": "summarize", "tags": ["요약", "기본"], "active": True, "owner": None}

text = json.dumps(data, ensure_ascii=False)     # 파이썬 → JSON 문자열
print(text)       # {"name": "summarize", "tags": ["요약", "기본"], "active": true, "owner": null}

back = json.loads(text)                         # JSON 문자열 → 파이썬
print(back["tags"][0])                          # 요약

with open("data.json", "w", encoding="utf-8") as f:     # 파일로 저장
    json.dump(data, f, ensure_ascii=False, indent=2)

with open("data.json", "r", encoding="utf-8") as f:     # 파일에서 읽기
    loaded = json.load(f)
print(loaded == data)    # True
```

- `dumps/loads` (s=string): 문자열과 변환 / `dump/load`: 파일과 변환
- `ensure_ascii=False`: 한글을 `요`처럼 바꾸지 않고 그대로 / `indent=2`: 보기 좋게 들여쓰기
- 잘못된 JSON을 읽으면 `json.JSONDecoderError` 발생 -> LLM 출력 파싱할 때 아주 자주 만나는 에러

``` python
import json

llm_output = '{"answer": "42", "confidence": 0.9'     # 닫는 괄호 빠짐 (LLM이 자주 하는 실수)
try:
    parsed = json.loads(llm_output)
except json.JSONDecodeError as e:
    print("LLM 출력 파싱 실패:", e)
    parsed = None
```

---

## 연습문제

### 1번
사용자가 입력한 두 수를 나누는 `divide(a_text, b_text)`를 만드세요. 숫자가 아니면 `"숫자를 입력하세요"`, 0으로 나누면 `"0으로 나눌 수 없습니다"`를 반환하고, 성공하면 결과(float)를 반환합니다.

``` python 
# 사용자가 입력한 두 수를 나누는 `divide(a_text, b_text)`를 만드세요.
#  숫자가 아니면 `"숫자를 입력하세요"`, 0으로 나누면 `"0으로 나눌 수 없습니다"`를 반환하고,
#  성공하면 결과(float)를 반환합니다.

def divide(a_text, b_text):
    try:
        a = float(a_text)
        b = float(b_text)
        return a / b
    except ValueError:
        return "숫자를 입력하세요"
    except ZeroDivisionError:
        return "0으로 나눌 수 없습니다"
    
print(divide("10", "4")) # 2.5
print(divide("10", "x")) # 숫자를 입력하세요
print(divide("10", "0")) # 0으로 나눌 수 없습니다
```

### 2번
`TokenLimitExceeded` 커스텀 예외를 만들고(속성 `limit`, `actual`), `check_tokens(text, limit)` 함수에서 `len(text) // 4 + 1`이 limit를 넘으면 이 예외를 발생시키세요. 호출하는 쪽에서 잡아서 `"한도 100, 실제 250"`처럼 출력하세요.

``` python
class TokenLimitExceeded(Exception):
    def __init__(self, limit, actual):
        super().__init__(f"토큰 한도 초과: {actual} > {limit}")
        self.limit = limit
        self.actual = actual

def check_tokens(text, limit):
    tokens = len(text) // 4 + 1
    if tokens > limit:
        raise TokenLimitExceeded(limit, tokens)
    return tokens

try:
    check_tokens("a" * 1000, 100)
except TokenLimitExceeded as e:
    print(f"한도 {e.limit}, 실제 {e.actual}")    # 한도 100, 실제 251
```

### 3번
`parse_llm_json(text)` 함수를 만드세요. LLM이 JSON 앞뒤에 잡담을 붙이는 경우가 많습니다.
- 먼저 그대로 `json.loads` 시도
- 실패하면 문자열에서 첫 `{`부터 미지막 `}`까지 잘라서 다시 시도
- 그래도 실패하면 `None` 반환

``` python
# 테스트 코드
print(parse_llm_json('{"a": 1}'))                               # {'a': 1}
print(parse_llm_json('네! 결과입니다: {"a": 1} 도움이 되었길!'))   # {'a': 1}
print(parse_llm_json('죄송해요, 모르겠어요'))                       # None
```

``` python
import json

def parse_llm_json(text):
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

        start = text.find("{")
        end = text.rfind("}")
        if start == -1 or end == -1:
            return None
        try:
            return json.loads(text[start:end + 1])
        except json.JSONDecodeError:
            return None
```

## 4번
`append_log(path, record)` 함수: 딕셔너리 `record`를 JSON 한 줄로 파일 끝에 이어쓰기 (이 형식을 JSONL 이라고 부르며 LLM 로그·학습 데이터에 표준처럼 쓰임). `read_logs(path)` 함수: 파일이 없으면 빈 리스트, 있으면 한 줄씩 `json.loads`한 리스트 반환. 깨진 줄은 건너뛰기.

``` python
import json
from pathlib import Path

def append_log(path, record):
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")
    
def read_logs(path):
    if not Path(path).exists():
        return []
    logs = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line == "":
                continue
            try:
                logs.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    
    return logs

append_log("runs.jsonl", {"prompt": "summarize", "tokens": 120})
append_log("runs.jsonl", {"prompt": "translate", "tokens": 40})
print(read_logs("runs.jsonl"))
print(read_logs("없는파일.jsonl"))   # []
```


``` python
# log 폴더 형성 포함

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent      # Path(__file__) : 현재 위치 (pwd) / resolve().parent : 경로를 절대 경로로 정규화 / 상위 디렉토리 가져오기
LOG_DIR = BASE_DIR / "logs"
LOG_FILE = LOG_DIR / "runs.jsonl"

LOG_DIR.mkdir(parents=True, exist_ok=True)


def append_log(path, record):
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")

def read_logs(path):
    path = Path(path)
    if not path.exists():
        return []
    logs = []

    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                logs.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return logs


append_log(LOG_FILE, {"prompt": "summarize", "tokens": 120})
append_log(LOG_FILE, {"prompt": "translate", "tokens": 40})

print(read_logs(LOG_FILE))
```