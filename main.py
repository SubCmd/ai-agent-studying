import numpy as np

vocab = {"왕": 0, "여왕": 1, "남자": 2, "여자": 3, "사과": 4}
ids = np.array([vocab[t] for t in ["왕", "여자", "사과"]])
print("토큰 ID:", ids, "→ '사과(4)'가 '왕(0)'보다 4배 크다? 의미 없음")

onehot = np.eye(len(vocab))[ids]  # ① 원-핫: 크기 착시 제거
print("원-핫 shape:", onehot.shape, "| 왕:", onehot[0])

#            [왕족, 남성, 사람]  ← 설명용 축 (실제는 학습되고 이름 없음)
E = np.array(
    [
        [1.0, 1.0, 1.0],  # 왕
        [1.0, -1.0, 1.0],  # 여왕
        [0.0, 1.0, 1.0],  # 남자
        [0.0, -1.0, 1.0],  # 여자
        [0.0, 0.0, 0.0],
    ]
)  # 사과
print("임베딩 행렬 E shape:", E.shape, "= (사전 크기, 차원 수)")

lookup = E[ids]  # ② 임베딩 = 표에서 행 꺼내기
print("원-핫 @ E == E[ids] ?", np.array_equal(onehot @ E, lookup))
print("문장 → 행렬:\n", lookup)

v = E[vocab["왕"]] - E[vocab["남자"]] + E[vocab["여자"]]  # ③ 의미 산술
match = [t for t, i in vocab.items() if np.array_equal(E[i], v)]
print("왕 - 남자 + 여자 =", v, "→", match)
print(
    "파라미터 수:",
    E.size,
    "| 실제 예: 사전 100,000 × 1,024차원 =",
    f"{100_000 * 1024:,}",
)

# 토큰 ID: [0 3 4] → '사과(4)'가 '왕(0)'보다 4배 크다? 의미 없음
# 원-핫 shape: (3, 5) | 왕: [1. 0. 0. 0. 0.]
# 임베딩 행렬 E shape: (5, 3) = (사전 크기, 차원 수)
# 원-핫 @ E == E[ids] ? True
# 문장 → 행렬:
# [[ 1.  1.  1.]
# [ 0. -1.  1.]
# [ 0.  0.  0.]]
# 왕 - 남자 + 여자 = [ 1. -1.  1.] → ['여왕']
# 파라미터 수: 15 | 실제 예: 사전 100,000 × 1,024차원 = 102,400,000
