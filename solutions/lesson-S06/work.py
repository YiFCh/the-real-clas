from workbench.rerank import rank, rewrite, rerank


def improve(q,rows):
    text=rewrite(q)
    return [key for score,key in rerank(text, rank(text,rows),rows)]
