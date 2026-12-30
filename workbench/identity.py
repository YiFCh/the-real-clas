import os
import time
import jwt
from fastapi import Depends, Header, HTTPException

ACCOUNTS={"lin":"north","mei":"north","yan":"south"}


def secret():
    key=os.getenv("DESK_SECRET","")
    if len(key)<32:
        raise RuntimeError("需要独立的本地签名配置")
    return key


def issue(user,seconds=300):
    claims={"sub":user,"exp":int(time.time())+seconds,"aud":"desk","iss":"class"}
    return jwt.encode(claims,secret(),algorithm="HS256")


def identity(authorization: str = Header(default="")):
    scheme,space,token=authorization.partition(" ")
    if scheme.lower()!="bearer" or not token:
        raise HTTPException(401,"请登录")
    try:
        claims=jwt.decode(token,secret(),algorithms=["HS256"],audience="desk",
                          issuer="class",options={"require":["exp","sub"]})
    except jwt.InvalidTokenError:
        raise HTTPException(401,"登录无效")
    user=claims["sub"]
    if user not in ACCOUNTS:
        raise HTTPException(403,"访问已撤销")
    return {"user":user,"shop":ACCOUNTS[user]}


def headers(user):
    return {"Authorization":"Bearer "+issue(user)}


if __name__=="__main__":
    from unittest.mock import patch
    import secrets
    with patch.dict(os.environ,DESK_SECRET=secrets.token_hex(32)):
        print(identity(headers("lin")["Authorization"]))
