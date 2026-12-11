## 실습 1. 첫 스크립트와 타입 확인

``` python
count = 3
labxel = "3"

print(count + 2)
print(label + "2")
print(type(count) is int)

count = 4
print(count)
print(type(True) is int)

# 5
# 32
# True
# 4
# False
```

---

## 실습 2. 사용량 및 비용 계산

``` python
units = 120
price_per_unit = 3
cost = units * price_per_unit
print(f"cost={cost}원")

print(7 / 3)
print(7 // 3)
print(7 % 3)
print(0.1 + 0.2 == 0.3)

# cost = 360원
# 2.33
# 2
# 1
# False (부동소수점으로 인해 거짓일 수 있음)
```

---

## 실습 3. 입력값 검증과 등급 분류

``` python
raw = input("units: ").strip()

if raw.isascii() and raw.isdecimal() and len(raw) <= 4:
    units = int(raw)
    if units >= 1000:
        print("high")
    elif units >= 100:
        print("medium")
    else:
        print("low")

else:
    print("invalid")
```

---

## 실습 4. 누적 계산

``` python
total = 0
for day in range(1, 4):
    units = day * 10
    total += units
    print(f"day={day}, total={total}")
print(f"final={total}")

# day=1, total=10
# day=2, total=30
# day=3, total=60
# final=60
```

---

## 실습 5. 종료 가능한 입력 루프

```python
total = 0
while True:
    raw = input("units or q: ").strip().lower()
    if raw == "q":
        break
    if not (raw.isascii() and raw.isdecimal() and len(raw) <= 4):
        print("invalid")
        continue
    total += int(raw)
    print(f"total={total}")
print("bye")

# 10
# s
# 20
# q
# 입력시
# units or q: total=10
# units or q: invalid
# units or q: total=30
# units or q: bye
```

### 오류 종류와 추적
1. 문법 오류(SyntaxError) : 실행 전에 문법 분석 단계에서 발견됨.
2. 이름 오류(NameError) : 실행 중 아직 연결되지 않은 이름 읽음.
3. 타입 오류(TypeError) : 허용되지 않는 타입끼리 연산함.
4. 값 오류(ValueError) : 타입은 적절하지만 변환할 수 없는 값.
5. 0으로 나누는 오류(ZeroDivisionError) : 나눗셈의 분모가 0.

---

## 연습문제

### 초급
1. M01-E1: units = 125, unit_price = 4를 사용하여 cost=500원을 출력한다. f-string을 사용한다.

units = 125
unit_price = 4
cost = units * unit_price

print(f"cost = {cost}원")

2. - M01-E2: 17 // 5, 17 % 5, "17" + "5", type(False) is int의 결과와 이유를 적는다.

3, 2, 175, False


### 중급
1. M01-E3: 한 줄의 입력을 받고 0~9999의 ASCII 숫자만 허용하여 500 이상이면 large, 미만이면 small, 잘못된 값이면 invalid를 출력한다. 0, 499, 500, 9999, 10000, 공백을 시험한다.

value = input("units : ").strip()

if value.isascii() and value.isdecimal() and len(value) <= 4:
    units = int(value)
    if units >= 500:
        print("large")
    else:
        print("small")
else:
    print("invalid")


2. M01-E4: 1~20에서 3으로 나누어떨어지는 정수만 더한다. 각 숫자와 누적합, 최종합을 출력한다. %, for, if만 활용한다.

total = 0
for n in range(1, 21):
    if n % 3 == 0:
        total += n
        print(f"숫자 : {n}, 누적합 : {total}")
print(f"최종합 : {total}")


### 고급

1. M01-E5: 가상의 API 사용량을 q까지 입력한다. 정상 입력의 횟수와 합계, 잘못된 입력의 횟수를 관리한다. 종료할 때 세 값을 출력한다. 10, bad, 20, q라면 count=2, total=30, invalid=1이다.

count = 0
total = 0
invalid = 0
while True:
    raw = input("units or q: ").strip().lower()
    if raw == "q":
        break
    if not (raw.isascii() and raw.isdecimal() and len(raw) <= 4):
        invalid += 1
        continue
    count += 1
    total += int(raw)
print(f"count={count}, total={total}, invalid={invalid}")

2. M01-E6: budget = 100, unit_price = 3으로 1단위씩 비용을 누적한다. 다음 단위 추가가 예산을 넘기기 직전에 멈춘다. 허용 단위 수와 잔액을 출력한다. 무한 루프가 발생하지 않음을 설명한다.

budget = 100
unit_price = 3
units = 0
while (units + 1) * unit_price <= budget:
    units += 1
print(f"units={units}, remaining={budget - units * unit_price}")


### 디버깅 문제

1. M01-D1: 입력 10을 넣었을 때 왜 오류가 나는가? 고쳐서 정상 출력 15를 만든다(형식 검증 포함).

``` python
units = input("units: ")
print(units + 5)
```

``` python
# 형 변환
units = input("units: ")
print(int(units) + 5)
```

2. M01-D2: 0, 1, 2를 출력하고 종료되어야 하는 코드가 종료되지 않는다. 원인을 찾고 수정한다.

``` python
n = 0
while n < 3:
    print(n)
```

``` python
# count 1씩 증가
n = 0
while n < 3:
    print(n)
    n += 1
```


### 실무미션

budget = 1000
price = 3
total_units = 0
while True:
    raw = input("units or q: ").strip().lower()
    if raw == "q":
        break
    if not (raw.isascii() and raw.isdecimal() and len(raw) <= 4):
        print("invalid")
        continue
    units = int(raw)
    next_cost = (total_units + units) * price
    if next_cost > budget:
        print("budget exceeded")
        continue
    total_units += units
    print(f"units={total_units}, cost={next_cost}, remaining={budget - next_cost}")
print(f"final units={total_units}, cost={total_units * price}")