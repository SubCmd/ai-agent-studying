# 01. 개발 환경과 import: 코드를 여러 파일로 나누기

## 1. 왜 파일을 나눠야 하는지?

실무 프로젝트는 수만 줄...  
한 파일에 다 넣으면 찾기도, 여러 명이 동시에 고치기도, 테스트하기도 어렵다.  
→ 역할별로 파일을 나누고, 필요한 것을 import로 가져다 사용해야 한다.

---

## 2. 모듈과 import

모듈 `.py`파일 하나. 다른 파일의 함수, 클래스, 변수를 가져다 사용

```
my_project/
├── text_utils.py
└── main.py
```

``` python
# text_utils.py
MAX_LEN = 100

def estimate_tokens(text):
    return len(text) // 4 + 1

class Truncator:
    def __init__(self, max_len):
        self.max_len = max_len

    def cut(self, text):
        return text[:self.max_len]
```

``` python
# main.py
import text_utils                       # ① 모듈 전체를 가져오기

print(text_utils.estimate_tokens("hello world"))
print(text_utils.MAX_LEN)

from text_utils import Truncator        # ② 필요한 것만 골라 가져오기
t = Truncator(5)
print(t.cut("abcdefg"))

from text_utils import estimate_tokens as est   # ③ 별명(alias) 붙이기
print(est("hi"))

import text_utils as tu                 # ④ 모듈에 별명
print(tu.MAX_LEN)
```

| 형태 | 사용법 | 언제 |
| --- | ------ | ---- |
| `import 모듈` | `모듈, 이름` | 어디서 온 이름인지 분명히 하고 싶을 때 |
| `from 모듈 import 이름` | `이름` | 자주 쓰는 것 몇 개만 |
| `import 모듈 as 별명` | `별명.이름` | 이름이 길 때 (`import pandas as pd`) |

---

## 3. `if __name__ == "__main__":`
모듈을 import하면 그 파일의 코드가 위에서 한 번 실행됨.
테스트용 `print`가 import할 때마다 실행되면 곤란..

``` python
# text_utils.py
def estimate_tokens(text):
    return len(text) // 4 + 1

if __name__ = "__main__":
    # 이 파일을 "직접" 실행했을 때만 동작 (python text_utils.py)
    # 다른 파일에서 import할 때는 실행 안 됨
    print("테스트:", estimate_tokens("hello world"))
```

- 파일을 직접 실행하면 그 파일의 `__name__`은 `"__main__"`
- import되면 `__name__`은 모듈 이름(`"text_utils"`)

---

## 4. 패키지: 모듈을 폴더로 묶기
패키지 = 모듈들이 들어있는 폴더 (안에 `__init__.py`파일을 둠)

```
my_project/
├── prompthub/
│   ├── __init__.py
│   ├── models.py
│   └── utils/
│       ├── __init__.py
│       └── text.py
└── main.py
```

``` python
# main.py
from prompthub.models import Prompt
from prompthub.utils.text import estimate_tokens # 절대 경로 (권장)
```

점(`.`)으로 폴더 경로를 표현한다. 실행은 항상 프로젝트 최상위 폴더(`my_project/`)에서 해야함!! (습관처럼 이용하기)

---

## 5. 표준 라이브러리: 설치 없이 쓰는 모듈들

``` python
import random
print(random.randint(1, 6))              # 1~6 정수 하나
print(random.choice(["a", "b", "c"]))    # 하나 골라
```

``` python
from datetime import datetime, timedelta

now = datetime.now()
print(now)                                # 2026-12-16 18:30:12.123456
print(now.strftime("%Y-%m-%d %H:%M"))     # 원하는 형식의 문자열로
print(now.isoformat())                    # 2026-12-16T18:30:12.123456 (API에서 많이 쓰는 형식)
yesterday = now - timedelta(days=1)
parsed = datetime.fromisoformat("2026-12-16T09:00:00")   # 문자열 → datetime
print(parsed.hour)                        # 9
```

``` python
from pathlib import Path

data_dir = Path("data")                   # 경로 객체
file_path = data_dir / "prompts.json"     # / 연산자로 경로 연결 (03의 __add__처럼 특수 메서드!)
print(file_path)                          # data/prompts.json
print(file_path.name, file_path.suffix)   # prompts.json .json
print(file_path.exists())                 # 파일이 있는지 True/False
data_dir.mkdir(exist_ok=True)             # 폴더 만들기 (이미 있으면 그냥 넘어감)
```

---

## 6. 가상환경(venv)과 pip: 외부 라이브러리 설치
FastAPI, pandas 같은 외부 라이브러리는 `pip`로 설치한다. 그런데 프로젝트 A는 pandas 2.0, 프로젝트 B는 pandas 3.0이 필요하다면? → 프로젝트마다 독립된 설치 공간 = 가상환경

``` python
# 1) 프로젝트 폴더에서 가상환경 만들기 (.venv 폴더가 생김)
python -m venv .venv

# 2) 활성화
source .venv/bin/activate          # 맥/리눅스
.venv\Scripts\activate             # 윈도우 PowerShell

# 3) 활성화되면 프롬프트 앞에 (.venv) 표시. 이제 설치
pip install httpx

# 4) 설치 목록 저장 / 다른 컴퓨터에서 똑같이 설치
pip freeze > requirements.txt
pip install -r requirements.txt

# 5) 비활성화
deactivate
```

- `.venv` 폴더는 Git에 올리지 않는다. 단, `requirements.txt`만 공유 (중요)
- 요즘 실무에서는 `uv`를 많이 사용한다. (빠름! `uv venv`, `uv pip install ...`)

---

## 연습문제

### 1번


### 2번


### 3번


### 4번