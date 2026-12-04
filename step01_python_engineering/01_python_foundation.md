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

## 실습 3. 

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

## 실습 3. 

``` python
```