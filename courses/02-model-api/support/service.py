import http.client
from support.decision import decide


def process(fetch, allowed, limit, events):
    if type(limit) is not int:
        return {"state": "预算无效"}
    if limit not in [1, 2]:
        return {"state": "预算无效"}
    for attempt in range(1, limit + 1):
        try:
            packet = fetch()
            code = packet["status"]
        except TimeoutError:
            code = "timeout"
        except OSError:
            code = "network"
        except http.client.HTTPException:
            code = "protocol"
        events.append({"attempt": attempt, "code": code})
        if code == 200:
            return decide(packet, allowed)
        if code in [401, 403]:
            return {"state": "访问拒绝"}
        if code not in [429, 503, "timeout"]:
            return {"state": "传输失败"}
    return {"state": "次数耗尽"}


if __name__ == "__main__":
    def busy():
        return {"status": 503}


    events = []
    print(process(busy, "A7", 2, events))
    print(events)
