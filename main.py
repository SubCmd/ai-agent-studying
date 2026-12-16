# 신경망 기초: 뉴런 → 층 → 활성화 함수 (순수 NumPy)
import numpy as np
relu = lambda z: np.maximum(0, z)            # 활성화 함수: 음수는 0, 양수는 그대로

# 특징 2개(진동 이상?, 온도 이상?) → "둘 중 하나만 이상"일 때 점검(1)  ※ XOR 패턴
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y = np.array([0, 1, 1, 0])

# ① 뉴런 1개 = Day 5의 x @ w + b. 직선 하나로는 이 패턴을 못 맞힌다
best = min(np.mean(((X @ w + b) > 0) != y)
           for w in np.random.default_rng(0).uniform(-3, 3, (5000, 2)) for b in np.linspace(-3, 3, 13))
print("뉴런 1개 최소 오답률:", best)

# ② 층 = 뉴런 여러 개를 나란히: 가중치 벡터 → 가중치 행렬 W1 (2특징 × 2뉴런)
W1 = np.array([[1, 1], [1, 1]]); b1 = np.array([0, -1])
w2 = np.array([1, -2]);          b2 = 0      # 출력 뉴런 1개
H = relu(X @ W1 + b1)                        # 은닉층 출력 shape (4, 2)
print("은닉층 H:\n", H)
print("2층 + ReLU 예측:", H @ w2 + b2, "정답:", y)

# ③ 활성화 함수를 빼면? 두 층이 행렬 하나로 합쳐진다 = 뉴런 1개와 같음
W_merged = W1 @ w2; b_merged = b1 @ w2 + b2
print("ReLU 없이 2층:", X @ W1 @ w2 + b1 @ w2 + b2, "= 1층:", X @ W_merged + b_merged)
print("파라미터 수:", W1.size + b1.size + w2.size + 1)

'''
뉴런 1개 최소 오답률: 0.25
은닉층 H:
 [[0 0]
 [1 0]
 [1 0]
 [2 1]]
2층 + ReLU 예측: [0 1 1 0] 정답: [0 1 1 0]
ReLU 없이 2층: [2 1 1 0] = 1층: [2 1 1 0]
파라미터 수: 9
'''