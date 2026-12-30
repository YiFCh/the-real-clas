from contextvars import ContextVar
from uuid import uuid4
from workbench.service import graph, service, identity
from workbench.desk import intent, article, shipping, DAY, DOCS, validate, classify

current = ContextVar("request",default=None)


def guarded(day=DAY, model=None, search=article, reader=shipping, observe=None):
    def measure(stage, function, *args):
        if observe:
            return observe(current.get(),stage,function,*args)
        return function(*args)

    def decide(q):
        expected = measure("分类",intent,q)
        if not model:
            return expected
        for attempt in range(2):
            try:
                answer = measure("模型",model,q)
                if answer == {"intent":expected}:
                    return expected
                return "澄清"
            except TimeoutError:
                continue
            except ValueError:
                break
        return "澄清"

    def cite(shop,q,when):
        try:
            _,candidate = measure("检索",search,shop,q,when)
        except (TimeoutError,ValueError,TypeError):
            return [],None
        source = validate(DOCS,shop,when,classify(q),candidate)
        return [],source

    def status(*args):
        try:
            value = measure("订单",reader,*args)
        except TimeoutError:
            return None
        if value in ("已发货","未发货"):
            return value
        return None

    return graph(day,decide,status,cite)


def create(path,day=DAY,writer=identity,**options):
    app = service(path,day,guarded(day,**options),writer)

    @app.middleware("http")
    async def identify(request,call_next):
        key = uuid4().hex
        request.state.rid = key
        token = current.set(key)
        try:
            response = await call_next(request)
            response.headers["X-Request-ID"] = key
            return response
        finally:
            current.reset(token)
    return app


if __name__=="__main__":
    from workbench.service import Question
    state = {"question":Question(q="A7 发货了吗"),"actor":("lin","north")}
    print(guarded(model=lambda q:{"intent":"退款"}).invoke(state)["kind"])
