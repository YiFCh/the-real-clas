import json
import redis


def key(shop,user,version,topic):
    return "desk:"+json.dumps([shop,user,version,topic])


def cached(client,who,version,topic,permitted,read):
    if not permitted(who):
        raise PermissionError("已撤权")
    k=key(who["shop"],who["user"],version,topic)
    try:
        hit=client.get(k)
    except redis.RedisError:
        hit=None
    if hit is not None:
        return hit
    value=read()
    if value is not None:
        try:
            client.set(k,value,ex=30)
        except redis.RedisError:
            pass
    return value


def local():
    return redis.Redis(host="127.0.0.1",port=16389,decode_responses=True,
                       socket_timeout=1,socket_connect_timeout=1)


if __name__=="__main__":
    print(key("north","lin","v2","退货"))
