# 초급 FDE 문제

## 문제 1. 카페 주문 금액 계산기

- 의뢰인의 요청
> “같은 음료를 여러 잔 주문했을 때 결제 금액을 계산하고 싶어요. 쿠폰이 있으면 주문 전체에서 1,000원을 할인해 주세요.”

### 요구사항
1. 음료 한 잔의 가격, 주문 수량, 쿠폰 보유 여부를 받습니다.
2. 상품 총액은 한 잔 가격 × 수량입니다.
3. 쿠폰이 있으면 주문 전체에서 최대 1,000원을 할인합니다.
4. 상품 총액이 1,000원보다 작으면 해당 금액까지만 할인합니다.
5. 주문 수량이 0 이하이면 주문 수량 오류를 안내하고 결제 계산을 진행하지 않습니다.
6. 정상 주문에서는 상품 총액, 실제 할인액, 최종 결제 금액을 보여줍니다.
> 한 잔의 가격은 양의 정수이며, 쿠폰 보유 여부는 True 또는 False로 전달된다고 가정하세요.

#### 시작 데이터
``` python
unit_price = 4500
quantity = 3
has_coupon = True
```

``` python
def calculated_order(unit_price, quantity, has_coupon):
    if quantity <= 0:
        print("오류 : 주문 수량은 1잔 이상이어야 합니다.")

    total_price = unit_price * quantity

    if has_coupon:
        discount = min(total_price, 1000)
    else:
        discount = 0

    final_price = total_price - discount

    print(f"상품 총액 : {total_price}")
    print(f"할인 금액 : {discount}")
    print(f"최종 결제 : {final_price}")

unit_price = 4500
quantity = 3
has_coupon = True

calculated_order(unit_price, quantity, has_coupon)
```

---

## 문제 2. 공부 기록 요약 프로그램

- 의뢰인의 요청
> “매일 공부한 시간을 기록하고 있어요. 지금까지 총 몇 분 공부했고, 하루 평균은 얼마인지, 목표를 달성한 날은 며칠인지 보고 싶어요.”

### 요구사항
1. 하루 공부 시간이 들어 있는 리스트와 하루 목표 시간을 받습니다.
2. 리스트의 항목 하나는 하루의 기록입니다.
3. 기록된 일수, 총 공부 시간, 하루 평균, 목표 달성 일수, 가장 많이 공부한 날의 시간을 구합니다.
4. 공부 시간이 목표 시간 이상이면 목표 달성입니다.
5. 0분인 날도 기록된 일수와 평균 계산에 포함합니다.
6. 리스트가 비어 있으면 기록 없음만 표시합니다.
> 공부 시간은 0 이상의 정수, 목표 시간은 양의 정수라고 가정하세요.

#### 시작 데이터
``` python
study_minutes = [40, 0, 65, 30, 90]
daily_goal = 60
```

``` python
def study_summarize(study_minutes: list, daily_goal: int):
    if not study_minutes:
        print("기록 없음")

    total, avg = 0, 0
    for i in study_minutes:
        total += i
    
    avg = total / len(study_minutes)

    goal = sum(1 for min in study_minutes if min >= daily_goal)

    max_time = max(study_minutes)

    print(f"기록된 일수: {len(study_minutes)}일")
    print(f"총 공부 시간 : 총 {total}분")
    print(f"하루 평균: {avg:.1f}분")
    print(f"목표 달성: {goal}일")
    print(f"최대 공부 시간: {max_time}분")

study_minutes = [40, 0, 65, 30, 90]
daily_goal = 60

study_summarize(study_minutes, daily_goal)
```

---

## 문제 3. 과제 미제출자 확인 프로그램

- 의뢰인의 요청
> “전체 학생 명단과 과제 제출 기록이 있어요. 제출하지 않은 학생을 찾아주세요.
> 같은 학생이 여러 번 제출하는 경우도 있어요.”

### 요구사항
1. 전체 학생 명단과 제출 기록을 받습니다.
2. 전체 학생 명단에는 같은 이름이 중복되지 않는다고 가정합니다.
3. 같은 학생이 여러 번 제출해도 제출 인원은 한 명으로 계산합니다.
4. 전체 학생 명단에 없는 사람의 제출 기록은 집계에서 제외합니다.
5. 미제출자는 전체 학생 명단에 등장한 순서대로 보여줍니다.
6. 전체 인원, 제출 인원, 미제출 인원, 미제출자 명단을 보여줍니다.
7. 전달받은 원본 명단과 제출 기록은 변경하지 않습니다.

#### 시작 데이터
``` python
students = ["민수", "지연", "수빈", "도윤"]
submissions = ["지연", "지연", "수빈", "영수"]
```

``` python
def project_submit(students: list, submissions: list):
    
    student_set = set(students)

    submitted_set = {name for name in submissions if name in students}

    missing_students = [name for name in students if name not in submitted_set]

    total_count = len(students)
    submitted_count = len(submitted_set)
    missing_count = len(missing_students)


    print(f"전체 학생: {total_count}명")
    print(f"제출 학생: {submitted_count}명")
    print(f"미제출 학생: {missing_count}명")
    print(f"미제출자 명단: {', '.join(missing_students) if missing_students else '없음'}")

students = ["민수", "지연", "수빈", "도윤"]
submissions = ["지연", "지연", "수빈", "영수"]

project_submit(students, submissions)
```

---
# 중급 FDE 문제

## 문제 1. 온라인 쇼핑몰 주문 처리 시스템

- 의뢰인의 요청
> 저는 온라인 쇼핑몰을 운영하고 있습니다. 고객이 여러 상품을 한 번에 주문하면 결제 금액을 계산하고 재고를 자동으로 차감하고 싶습니다. 단, 주문한 상품 중 하나라도 재고가 부족하면 전체 주문을 취소해야 합니다.

1. 초기 데이터
``` python
products = {
    "keyboard": {
        "price": 50000,
        "stock": 5
    },
    "mouse": {
        "price": 30000,
        "stock": 10
    },
    "monitor": {
        "price": 200000,
        "stock": 3
    }
}
```

2. 고객 주문 정보
``` python

```