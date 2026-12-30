from support.protocol import reply


def first_text(data):
    try:
        return reply(data)["text"]
    except ValueError:
        return None
