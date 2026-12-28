# 유사도: 내적 vs 코사인 (순수 NumPy)
import numpy as np

#        [엔진, 온도, 일정]  ← 설명용 축 (실제 임베딩은 학습되고 축 이름 없음)
docs = {
    "엔진 과열 점검 절차": np.array([0.9, 0.8, 0.0]),
    "구동부 온도 상승 대응": np.array([0.7, 0.9, 0.1]),
    "회의실 예약 일정 안내": np.array([0.0, 0.1, 0.9]),
    "엔진 정비 매뉴얼 전권(긴 문서)": np.array([3.0, 0.5, 1.5]),
}

q = np.array([0.8, 0.9, 0.0])  # 질문: "엔진이 뜨거워요"
names, D = list(docs), np.array(list(docs.values()))  # D: (문서 4, 차원 3)

dot = D @ q  # ① 내적: 방향 × 길이
norm = np.linalg.norm(D, axis=1)  # 각 문서 벡터의 길이
cos = dot / (norm * np.linalg.norm(q))  # ② 코사인: 길이를 나눠 없애고 방향만
for n, d, l, c in zip(names, dot, norm, cos):
    print(f"{n:<22} 내적 {d:5.2f} | 길이 {l:4.2f} | 코사인 {c:5.3f}")

print("내적 1등  :", names[np.argmax(dot)])
print("코사인 1등:", names[np.argmax(cos)])
top2 = np.argsort(-cos)[:2]  # ③ 상위 k개 = 검색 결과
print("코사인 Top-2:", [names[i] for i in top2])

Dn = D / norm[:, None]  # ④ 미리 정규화(길이 1)해 두면
qn = q / np.linalg.norm(q)
print("정규화 후 내적 == 코사인 ?", np.allclose(Dn @ qn, cos))
print(
    "코사인 범위 예: 같은 방향",
    round(float(qn @ qn), 2),
    "| 반대 방향",
    round(float(qn @ -qn), 2),
)

# 엔진 과열 점검 절차            내적  1.44 | 길이 1.20 | 코사인 0.993
# 구동부 온도 상승 대응           내적  1.37 | 길이 1.14 | 코사인 0.994
# 회의실 예약 일정 안내           내적  0.09 | 길이 0.91 | 코사인 0.083
# 엔진 정비 매뉴얼 전권(긴 문서)     내적  2.85 | 길이 3.39 | 코사인 0.698
# 내적 1등  : 엔진 정비 매뉴얼 전권(긴 문서)
# 코사인 1등: 구동부 온도 상승 대응
# 코사인 Top-2: ['구동부 온도 상승 대응', '엔진 과열 점검 절차']
# 정규화 후 내적 == 코사인 ? True
# 코사인 범위 예: 같은 방향 1.0 | 반대 방향 -1.0
