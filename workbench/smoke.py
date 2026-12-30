"""只访问本机教学 Compose。"""
from pathlib import Path
import sys
import httpx
from workbench.identity import headers


def smoke(step):
    file = Path(".runtime/draft.txt")
    with httpx.Client(base_url="http://127.0.0.1:18087",headers=headers("lin"),
                      timeout=20,trust_env=False) as client:
        reply = client.post("/assist",json={"q":"A7 发货了吗，退货几天"})
        reply.raise_for_status()
        data = reply.json()
        if data["status"]!="未发货" or data["source"]["id"]!="N2":
            raise ValueError("业务核验失败")
        if step=="start":
            draft=client.post("/drafts",json={"code":"A7"})
            draft.raise_for_status()
            file.write_text(draft.json()["id"],encoding="ascii")
            return "核对成功，等待确认"
        if step not in ("confirm","again"):
            raise ValueError("未知步骤")
        url="/drafts/"+file.read_text(encoding="ascii")+"/confirm"
        answer=client.post(url,json={"yes":True})
        answer.raise_for_status()
        if answer.json()["created"] != (step=="confirm"):
            raise ValueError("工单数量不符")
        return "核对成功，首次写入" if step=="confirm" else "核对成功，未重复写入"


if __name__=="__main__":
    print(smoke(sys.argv[1]))
