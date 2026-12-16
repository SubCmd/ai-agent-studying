# 01. 클래스와 객체

## 1. 왜 클래스가 필요한가?

``` python
msg1 = {"role": "user", "content": "안녕"}
msg2 = {"role": "assistant", "content": "안녕하세요!"}

def preview(msg):
    return f"[{msg['role']}] {msg['content'][:10]}"

print(preview(msg1))
```

- 문제점
1. "role"을 "rol"로 오타 내도 막을 수 없음
2. 데이터와 기능이 따로 놂

- 클래스란?
: 데이터(속성) + 기능(메서드)을 하나로 묶은 설계도 객체(인스턴스)
= 설계도로 찍어낸 실제 물건

비유 : 붕어빵 틀 = 클래스, 붕어빨 하나하나 = 객체

``` python
class Message:
    pass        # 아무 내용 없는 클래스

m1 = Message()  # 클래스를 호출하면 객체가 만들어진다
m2 = Message()

print(type(m1)) # <class '__main__.Message'>
print(m1 == m2) # False → 같은 틀에서 나왔지만 서로 다른 객체
```

---

## 2. `__init__`과 `self`: 객체가 태어날 때 실행되는 함수

``` python
class Message:
    def __init__(self, role, content):
        self.role = role  # 이 객체의 role 속성
        self.content = content  # 이 객체의 content 속성


m1 = Message("user", "안녕")
m2 = Message("assistant", "안녕하세요!")

print(m1.role, m1.content)  # user 안녕
print(m2.role, m2.content)  # assistant 안녕하세요!
```

| 용어 | 의미 |
| --- | --- |
| `__init__` | 객체가 만들어질 때 자동으로 호출되는 초기화 메서드 (생성자) |
| `self` | "지금 만들어지고 있는 / 지금 사용 중인 바로 그 객체" |
| `self.role = role` | 매개변수 `role` 값을 객체의 속성 `role`에 저장 |
| `m1.role` | 점(`.`)으로 객체의 속성에 접근 |


### 기본값 사용하는 경우

``` python
class Message:
    def __init__(self, role, content, tokens=0):
        self.role = role
        self.content = content
        self.tokens = tokens


m = Message("user", "hi")
print(m.tokens)  # 0
```

``` python
class Message:
    def __init__(self, role, content):
        self.role = role
        self.content = content

    def preview(self, length=0):
        return f"[{self.role}] {self.content[:length]}"

    def word_count(self):
        return len(self.content.split())


m = Message("user", "오늘 서울 날씨 어때?")
print(m.preview)  # [user] 오늘 서울 날씨 어때
print(m.preview(4))  # [user] 오늘 서
print(m.word_count())  # 4
```

---

## 연습문제

- 문제 1.
User 클래스를 만드세요. name, email 속성을 가지고, introduce() 메서드는 "안녕하세요, 저는 {name}입니다."를 반환합니다.

``` python
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def introduce(self):
        return f"안녕하세요, 저는 {self.name}입니다."


u = User("ted", "ted@gm.com")
print(u.introduce())

```

- 문제 2
BankAccount 클래스: owner, balance(기본값 0) 속성. deposit(amount)는 잔액을 늘리고, withdraw(amount)는 잔액이 충분할 때만 빼고 True, 부족하면 빼지 않고 False를 반환합니다.


``` python
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount

    def withdraw(self, amount):
        if amount > self.balance:
            return False
        self.balance = self.balance - amount
        return True


acc = BankAccount("Ted")
acc.deposit(1000)
print(acc.withdraw(300), acc.balance)  # True 700
print(acc.withdraw(5000), acc.balance)  # False 700
```

- 문제 3
TokenBudget 클래스를 만드세요. (LLM 호출 시 토큰 예산 관리)

``` python
class TokenBudget:
    def __init__(self, limit, used=0):
        self.limit = limit
        self.used = used

    def use(self, tokens):
        self.used = self.used + tokens

    def remaining(self):
        return self.limit - self.used

    def is_over(self):
        return self.used > self.limit


b = TokenBudget(1000)
b.use(800)
print(f"잔액: {b.remaining()}, {b.is_over()}")
b.use(300)
print(f"잔액: {b.remaining()}, {b.is_over()}")
```

- 문제 4. 
Conversation 클래스를 만드세요.
> 속성 messages : 빈 리스트로 시작 (각 원소는 {"role": ..., "content": ...} 딕셔너리)
> add(role, content) : 메시지 추가
> last() : 마지막 메시지 딕셔너리 반환, 비어 있으면 None
> count_by_role(role) : 해당 role의 메시지 개수 반환

``` python
class Conversation:
    def __init__(self):
        self.messages = []

    def add(self, role, content):
        self.messages.append({"role": role, "content": content})

    def last(self):
        if len(self.messages) == 0:
            return None
        return self.messages[-1]

    def count_by_role(self, role):
        count = 0
        for m in self.messages:
            if m["role"] == role:
                count += 1
        return count


c = Conversation()
c.add("user", "안녕")
c.add("assistant", "안녕하세요")
c.add("user", "날씨 알려줘")
print(c.last())  # {'role': 'user', 'content': '날씨 알려줘'}
print(c.count_by_role("user"))  # 2
```

---

# 02. 클래스 속성과 객체 협력

``` python
class ChatModel:
    provider = "openai"  # 클래스 속성: 모든 객체가 공유

    def __init__(self, model_name):
        self.model_name = model_name  # 인스턴스 속성 : 객체마다 따로


a = ChatModel("gpt-small")
b = ChatModel("gpt-large")

print(a.provider, b.provider)  # openai openai (공유)
print(a.model_name, b.model_name)  # gpt-small gpt-large (각자)
print(ChatModel.provider)  # openai (클래스 이름으로도 접근 가능)
```

| 구분 | 정의 위치 | 소유자 | 용도 |
| --- | ------ | ---- | ---- |
| 인스턴스 속성 | `__init__`안에서 `self.x = ...` | 각 객체 | 객체마다 다른 값 |
| 클래스 속성 | 클래스 바로 아래 | 클래스 (전체 공유) | 공통 설정값 |

- 속성을 읽는 순서?
: `a.provider`를 읽으면 파이썬은 1.객체 자신 -> 2.클래스 순서로 찾음

``` python
a.provider = "anthropic"   # a 객체에만 인스턴스 속성이 새로 생김
print(a.provider)          # anthropic  (객체 자신에서 찾음)
print(b.provider)          # openai     (클래스에서 찾음)
print(ChatModel.provider)  # openai     (클래스 속성은 그대로)
```

## 클래스 속성 활용 : 생성된 객체 수 세기

``` python
class Agent:
    count = 0

    def __init__(self, name):
        self.name = name
        Agent.count += 1  # ✅ 반드시 "클래스이름.속성"으로 수정

Agent("a")
Agent("b")
Agent("c")
print(Agent.count)
```

### 중요한 사항!
list, dict 등 바뀌는 값들은 반드시 `__init__` 안에서 만듬

---

## 2. 객체를 리스트/딕셔너리에 담기

``` python
class Document:
    def __init__(self, title, text):
        self.title = title
        self.text = text


docs = [
    Document("휴가 규정", "연차는 15일입니다."),
    Document("보안 규정", "비밀번호는 90일마다 변경합니다."),
    Document("복지 규정", "점심 식대를 지원합니다."),
]

for d in docs:
    if "비밀번호" in d.text:
        print(d.title)            # 보안 규정

by_title = {}
for d in docs:
    by_title[d.title] = d
print(by_title["휴가 규정"].text)   # 연차는 15일입니다.
```

## 3. 조합(Composition): 객체가 다른 객체를 가진다

``` python 
class Message:
    def __init__(self, role, content):
        self.role = role
        self.content = content


class Conversation:
    def __init__(self):
        self.messages = []

    def add(self, role, content):
        self.messages.append(Message(role, content))

    def to_list(self):
        result = []
        for m in self.messages:
            result.append({"role": m.role, "content": m.content})
        return result


class ChatBot:
    def __init__(self, name):
        self.name = name
        self.conversation = Conversation()

    def chat(self, user_text):
        self.conversation.add("user", user_text)
        answer = f"{self.name}: '{user_text}' 잘 들었어요."
        self.conversation.add("assistant", answer)
        return answer


bot = ChatBot("튜터봇")
bot.chat("안녕")
bot.chat("클래스 알려줘")
print(bot.conversation.to_list())
print(len(bot.conversation.messages))
```

- 객체를 다른 객체에 "넘겨주기"

``` python
class Retriever:
    def __init__(self, documents):
        self.documents = documents  # Document 객체 리스트를 받아서 보관

    def search(self, keyword):
        found = []
        for d in self.documents:
            if keyword in d.text:
                found.append()
        return found
        

r = Retriever(docs)
for d in r.search("규정") + r.search("연차"):
    print(d.title)
```