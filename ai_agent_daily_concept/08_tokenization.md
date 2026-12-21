# Day 8/100 · 기초개념 · 텍스트를 숫자로: 토큰화 개념

## 한 줄 정리
> 토큰화(tokenization)는 텍스트를 모델이 다룰 수 있는 작은 조각(토큰)으로 자르고, 각 조각을 사전(Vocabulary)에 있는 정수 ID로 바꾸는 과정이다.

```
 원문            자르기(토큰화)              사전에서 번호 찾기
 "slowest"  ──▶  [ "s" | "lowe" | "st" ]  ──▶  [ 7, 12, 13 ]
                    (서브워드 토큰 3개)          (토큰 ID 벡터)
 모델은 글자를 모른다. 모델이 보는 건 오직 오른쪽 숫자 줄뿐.
```

## 핵심 원리
- 왜 필요한가? 모델은 벡터와 행렬만 계산한다. 센서 값은 원래 숫자지만 글은 아니다.
글 -> 조각 -> 번호로 바꾸는 입구가 필요하고, 이게 텍스트 AI의 첫 단계이다.
반대로 모델 출력(ID)은 사전으로 다시 글자로 되돌린다. (디코딩) <br>

- 자르는 단위 3가지?
    1. 단어 단위 - 직관적이지만 사전이 폭발하고, 사전에 없는 단어는 `[UNK]`(모름)가 된다 (OOV 문제 - Out Of Vocabulary)
    2. 문자 단위 - 사전은 작고 OOV가 없지만, 문장이 엄청 긴 ID 줄이 되고 조각 하나하나에 의미가 거의 없다.
    3. 서브워드 단위 - 둘의 절충. 자주 나오는 조각(`lowe`, `st`)은 통째로, 드문 건 더 잘게. 오늘날 표준 <br>

- BPE(Byte Pair Encoding) : 문자에서 출발해 "말뭉치에 가장 자주 붙어 나오는 두 조각을 하나로 합치기"를 정해진 횟수만큼 반복한다. <br>

- 사전 크기 = 트레이드 오프 손잡이 : 사전이 크면 한 문장이 적은 토큰으로 끝나지만, 사전, 모델이 커지고 작으면 그 반대다. 실제 모델은 수만~수십만 개 토큰 사전을 쓰고, 문자 대신 바이트에서 출발해 어떤 글자든 쪼개 표현할 수 있게(=`UNK` 없음) 만든다. <br>

> 비유 : 레고 가게.
> 단어 단위 : "완성품만 파는 가게" (없는 모델은 못 삼)
> 문자 단위 : "1x1 블록만 있는 가게" (뭐든 되지만 조립이 끝없이 김)
> 서브워드 단위 : 미리 조립된 세트로, 나머지는 낱개로 파는 가게

---

## 실무 적용

텍스트 AI의 비용·속도·한계가 전부 "토큰 수" 로 계산
모델이 한 번에 읽을 수 있는 양(컨텍스트 윈도우), API 요금도 글자 수가 아니라 토큰 수 기준
같은 내용도 토큰화 방식에 따라 비용이 달라진다.
> 예시: 영어 위주로 학습된 경우, 한국어는 더 잘게 쪼개져 토큰이 늘어난다.
> PM 관점에서 "문서 1건 = 몇 토큰?"을 재는 습관이 기능 설계와 원가 계산 기본 <br>

- 신경 쓸 때: 텍스트를 모델에 넣는 모든 곳 - 긴 문서를 잘라 넣을 때, 비용 견적을 낼 때, 사내 약어 및 부품 코드처럼 특이한 문자열이 많을 때 <br>

- 직접 만들 필요 없을 때: 이미 학습된 모델을 쓸 땐 그 모델과 짝인 토크나이저를 그대로 사용한다. <br>

- 흔한 실수 1번: 토크나이저 섞어 쓰기
: A 모델 가전으로 만든 ID를 B모델에 넣으면 ID 12가 전혀 다른 조각을 뜻함. <br>

- 흔한 실수 2번: "글자 수 ≈ 토큰 수"로 견적
: 언어, 문자 종류, 특수기호에 따라 비율이 크게 다르다.
"견적은 반드시 실제 토크나이저로 샘플을 세어서 내기!" <br>

---

## Python 코드 예시 — 단어·문자·BPE 비교 (순수 Python)

``` python
# 텍스트를 숫자로: 단어·문자·서브워드(BPE) 토큰화 비교 (순수 Python)
from collections import Counter
corpus = ["low", "lower", "lowest", "newer", "newest", "wider"] * 5   # 학습용 말뭉치
new = "slowest"                                                       # 처음 보는 단어

word_vocab = {w: i for i, w in enumerate(sorted(set(corpus)))}
print("단어 사전: ", len(word_vocab), "개 | 'slowest →", word_vocab.get(new, "[UNK]"))
chars = sorted(set("".join(corpus)))
print("문자 사전:", len(chars), "개 | 'slowest' →", len(new), "토큰:", list(new))

def merge(toks, pair):                    # 붙어 있는 두 조각 pair를 하나로 합치기
    out, i = [], 0
    while i < len(toks):
        if i < len(toks) - 1 and (toks[i], toks[i+1]) == pair: out.append(toks[i] + toks[i+1]); i += 2
        else: out.append(toks[i]); i += 1
    return out

# BPE 학습: "가장 자주 붙어 나오는 쌍"을 하나로 합치는 걸 6번 반복

words, merges = [list(w) for w in corpus], []
for _ in range(6):
    pair = Counter(p for w in words for p in zip(w, w[1:])).most_common(1)[0][0]
    merges.append(pair); words = [merge(w, pair) for w in words]
print("학습된 병합:", ["+".join(p) for p in merges])

vocab = {t: i for i, t in enumerate(chars + ["".join(p) for p in merges])}
for w in ["lowest", new]:
    toks = list(w)
    for p in merges: toks = merge(toks, p)            # 추론: 학습 순서대로 병합 적용
    print(f"{w:8} → {toks} → ID {[vocab.get(t, '[UNK]') for t in toks]}")
print("사전 크기:", len(vocab))

# 단어 사전: 6 개 | 'slowest' → [UNK] 
# 문자 사전: 10 개 | 'slowest' → 7 토큰: ['s', 'l', 'o', 'w', 'e', 's', 't']
# 학습된 병합: ['w+e', 'l+o', 'lo+we', 's+t', 'n+e', 'ne+we']
# lowest   → ['lowe', 'st'] → ID [12, 13]
# slowest  → ['s', 'lowe', 'st'] → ID [7, 12, 13]
# 사전 크기: 16
```

---

## 면접 예상 질문
Q : 단어 단위 대신 서브워드(BPE) 토큰화를 사용하는 이유는?
A : 단어 단위는 사전이 너무 크고, 처음 보는 단어가 `[UNK]`가 되는 문제 발생 (OOV 문제), 문자 단위는 반대로 너무 길다. -> 서브워드는 자주 사용하는 조각을 통으로, 드문 단어는 조각 조합으로 표현해 사전 크기와 시퀀스 길이를 절충한다. (트레이드 오프 문제 해결)