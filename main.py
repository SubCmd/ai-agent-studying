def get_price(prices, name):
    try:
        return 1000 / prices[name]
    except KeyError:
        print(f"{name} 없음")
    except ZeroDivsionError as e:          # as e: 예외 객체를 변수로 받기
        print("0으로 나눔:", e)
    return None

get_price({"a": 0}, "a")    # 0으로 나눔: division by Zero
get_price({"a": 0}, "b")    # b 없음