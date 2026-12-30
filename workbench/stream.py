import asyncio
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, StreamingResponse

app=FastAPI()


async def events(source, disconnected):
    try:
        async for text in source:
            if await disconnected():
                return
            yield "data: "+text+"\n\n"
        yield "event: done\ndata: ok\n\n"
    except ValueError:
        yield "event: failed\ndata: invalid\n\n"
    finally:
        await source.aclose()


async def demo():
    yield "accepted"
    await asyncio.sleep(0.05)
    yield "checked"


@app.get("/events")
async def stream(request:Request):
    return StreamingResponse(events(demo(), request.is_disconnected),
                             media_type="text/event-stream")


@app.get("/",response_class=HTMLResponse)
def page():
    return """<pre id="out"></pre><script>
const s=new EventSource('/events');
const log=e=>document.getElementById('out').textContent+=e.data+'\\n';
s.onmessage=log;
for (const name of ['done','failed']) s.addEventListener(name,e=>{log(e);s.close()});
s.onerror=()=>{log({data:'断开'});s.close()};
</script>"""


if __name__=="__main__":
    from fastapi.testclient import TestClient
    with TestClient(app) as c:
        print(c.get("/events").text.strip())
