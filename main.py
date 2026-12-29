# 언어 모델 = 다음 토큰 예측 (순수 NumPy, 바이그램 카운트 모델)
import numpy as np

np.set_printoptions(precision=2, suppress=True)
corpus = [
    "엔진 온도 상승 경고",
    "엔진 온도 정상",
    "엔진 진동 상승 경고",
    "구동부 온도 상승 경고",
    "엔진 온도 상승 점검",
]
toks = [["<s>"] + s.split() + ["</s>"] for s in corpus]  # 문장 시작/끝 토큰
vocab = sorted({t for s in toks for t in s})
V = len(vocab)
idx = {t: i for i, t in enumerate(vocab)}

# ① 학습 데이터: 정답(레이블)은 '바로 다음 토큰' — 텍스트 자체가 레이블
pairs = [(idx[a], idx[b]) for s in toks for a, b in zip(s, s[1:])]
print(
    "사전",
    V,
    "개 | 학습 쌍",
    len(pairs),
    "개 | 예:",
    [(vocab[a], vocab[b]) for a, b in pairs[:3]],
)
C = np.full((V, V), 0.1)  # 안 본 조합도 0.1(스무딩)
for a, b in pairs:
    C[a, b] += 1  # ② '학습' = 이어짐 횟수 세기
logits = np.log(C)  # 점수(logit)로 보기


def softmax(z):
    e = np.exp(z - z.max())
    return e / e.sum()


def next_dist(tok):
    return softmax(logits[idx[tok]])  # ③ 추론: 다음 토큰 확률분포


p = next_dist("온도")
print(
    "P(다음 | '온도') 상위:",
    [(vocab[i], round(float(p[i]), 2)) for i in np.argsort(-p)[:3]],
    "| 합",
    p.sum().round(2),
)
seq = ["<s>", "엔진"]  # ④ 예측한 토큰을 붙이고 또 예측
while seq[-1] != "</s>" and len(seq) < 8:
    seq.append(vocab[int(np.argmax(next_dist(seq[-1])))])  # 가장 확률 높은 것 선택
print("생성:", " ".join(seq[1:-1]))
for s in ["엔진 온도 상승 경고", "경고 상승 온도 엔진"]:  # ⑤ 평가: 문장의 평균 손실
    t = ["<s>"] + s.split() + ["</s>"]
    loss = np.mean([-np.log(next_dist(a)[idx[b]]) for a, b in zip(t, t[1:])])
    print(f"'{s}' 평균 손실 {loss:.2f} | perplexity {np.exp(loss):.1f}")

# 사전 10 개 | 학습 쌍 24 개 | 예: [('<s>', '엔진'), ('엔진', '온도'), ('온도', '상승')]
# P(다음 | '온도') 상위: [('상승', 0.62), ('정상', 0.22), ('</s>', 0.02)] | 합 1.0
# 생성: 엔진 온도 상승 경고
# '엔진 온도 상승 경고' 평균 손실 0.41 | perplexity 1.5
# '경고 상승 온도 엔진' 평균 손실 3.90 | perplexity 49.6
