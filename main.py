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
for _ in range(10):
    pair = Counter(p for w in words for p in zip(w, w[1:])).most_common(1)[0][0]
    merges.append(pair); words = [merge(w, pair) for w in words]
print("학습된 병합:", ["+".join(p) for p in merges])

vocab = {t: i for i, t in enumerate(chars + ["".join(p) for p in merges])}
for w in ["lowest", new]:
    toks = list(w)
    for p in merges: toks = merge(toks, p)            # 추론: 학습 순서대로 병합 적용
    print(f"{w:8} → {toks} → ID {[vocab.get(t, '[UNK]') for t in toks]}")
print("사전 크기:", len(vocab))