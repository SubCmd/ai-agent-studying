<<<<<<< HEAD
# 설비 센서 데이터를 벡터·행렬로: 샘플 여러 개를 한 번에 예측하기
import numpy as np
import time
X = np.array([[60, 1.2, 30],      # 행 = 샘플(설비 1대 기록)
              [85, 4.1, 55],      # 열 = 특징(온도℃, 진동mm/s, 가동시간h)
              [72, 3.6, 40],
              [66, 1.6, 35]])
print("X.shape =", X.shape)       # (샘플 수, 특징 수)

w = np.array([0.5, 8.0, 0.2])     # 파라미터: 특징마다 가중치 1개 → 벡터
b = -40.0
x0 = X[0]                         # 샘플 1개 = 길이 3짜리 벡터
print("샘플 1개 점수:", round(x0 @ w + b, 2), "=", round(sum(xi*wi for xi, wi in zip(x0, w)) + b, 2))
print("전체 한 번에 :", (X @ w + b).round(2))  # (4,3) @ (3,) → (4,)

# 브로드캐스팅: 열(특징)마다 평균·표준편차로 표준화
X_std = (X - X.mean(axis=0)) / X.std(axis=0)
print("표준화 후 열 평균:", np.abs(X_std.mean(axis=0).round(6)), "열 표준편차:", X_std.std(axis=0).round(6))

# 반복문 vs 행렬 연산 속도 (샘플 100만 개)
big = np.random.default_rng(0).normal(size=(1_000_000, 3))
t = time.perf_counter(); s1 = [sum(r[j]*w[j] for j in range(3)) + b for r in big]; t1 = time.perf_counter() - t
t = time.perf_counter(); s2 = big @ w + b;                                     t2 = time.perf_counter() - t
print(f"반복문 {t1:.2f}s vs 행렬 {t2:.4f}s → 약 {t1/t2:.0f}배, 결과 같음: {np.allclose(s1, s2)}")

# X.shape = (4, 3)
# 샘플 1개 점수: 5.6 = 5.6
# 전체 한 번에 : [ 5.6 46.3 32.8 12.8]
# 표준화 후 열 평균: [0. 0. 0.] 열 표준편차: [1. 1. 1.]
# 반복문 1.08s vs 행렬 0.0042s → 약 255배, 결과 같음: True
=======
# User 클래스를 만드세요. name, email 속성을 가지고,
# introduce() 메서드는 "안녕하세요, 저는 {name}입니다."를 반환합니다.


class User:
    def __init__(self, name, email):
        self.name = (name,)
        self.email = email

    def introduce(self):
        return f"안녕하세요, 저는 {self.name}입니다."


u = User("ted", "ted@gm.com")
print(u.introduce())
>>>>>>> 3658988d7e8262807cfee05b756ab5afb1d96155
