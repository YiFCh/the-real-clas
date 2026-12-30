import math
from workbench.policy import DOCS, visible, DAY


def cosine(a,b):
    if len(a) != len(b):
        raise ValueError("维数")
    dot = aa = bb = 0
    for x,y in zip(a,b):
        dot = dot + x*y
        aa = aa + x*x
        bb = bb + y*y
    if not aa or not bb:
        return 0.0
    return dot/math.sqrt(aa*bb)


def encode(texts, neural=False):
    if neural:
        from openai import OpenAI
        with OpenAI(base_url="http://127.0.0.1:18284/v1",api_key="local",max_retries=0,timeout=60) as client:
            data = client.embeddings.create(input=texts,model="embedding").data
            return [row.embedding for row in data]
    from sklearn.feature_extraction.text import TfidfVectorizer
    model = TfidfVectorizer(analyzer="char",ngram_range=(1,2))
    model.fit(texts[1:])
    return model.transform(texts).toarray().tolist()


def nearest(question,rows,neural=False):
    if not rows:
        return []
    vectors = encode([question]+[r["text"] for r in rows],neural)
    scored = []
    for row, vector in zip(rows,vectors[1:]):
        score = cosine(vectors[0],vector)
        if score > 0:
            scored.append((score,row["id"]))
    return sorted(scored,reverse=True)


if __name__ == "__main__":
    print(cosine([1,0],[3,4]))
    print(nearest("寄回邮费谁付",visible(DOCS,"north",DAY)))
