from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel, ConfigDict, Field
from workbench.orders import lookup


class Input(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    code: str = Field(pattern="^[A-Z][0-9]{1,5}$")


def create(reader):
    app=FastAPI()

    @app.post("/preview")
    def preview(body: Input):
        result=reader("lin","north",body.code,"status")
        if result["state"]!="成功":
            raise HTTPException(404,"不可查询")
        return {"status":result["value"]}

    return app


if __name__=="__main__":
    with TestClient(create(lookup)) as c:
        for body in [{"code":"A7"},{"code":"B2"},{"code":7}]:
            r=c.post("/preview",json=body)
            print(r.status_code)
