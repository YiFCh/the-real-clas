def frame(text):
    if not isinstance(text,str) or "\n" in text or "\r" in text:
        raise ValueError("不是单行")
    return "data: "+text+"\n\n"
