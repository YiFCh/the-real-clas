from secrets import token_hex, randbelow
from unittest.mock import Mock


def test_limits(w):
    fetch, parse = Mock(return_value={"status":401}), Mock()
    events = []
    for n in (0,-1,1.0,True,None,"2",False,3):
        assert w.route(fetch,parse,"A7",n,events) == {"state":"预算无效"}
    assert events == []
    fetch.assert_not_called()
    parse.assert_not_called()


def test_transient(w):
    key = "Q"+str(12+randbelow(300))
    text = token_hex(9)
    draft = {"order_id":key, "intent":"shipment", "needs_callback":True}
    for fault, tag in [(TimeoutError("私有"), "timeout"), ({"status":503},503)]:
        events = [{"prior":1}]
        fetch = Mock(side_effect=[fault, {"status":200, "text":text}])
        parse = Mock(return_value=draft)
        assert w.route(fetch,parse,key,2,events) == {"state":"待确认","draft":draft}
        assert fetch.call_count == 2
        parse.assert_called_once_with(text)
        assert events == [{"prior":1},{"attempt":1,"code":tag},{"attempt":2,"code":200}]
    for n in (1,2):
        fetch = Mock(side_effect=TimeoutError)
        events = []
        assert w.route(fetch, None,key,n,events) == {"state":"次数耗尽"}
        assert fetch.call_count == len(events) == n


def test_stop(w):
    for code,label in [(401,"拒绝"),(403,"拒绝"),(429,"限流"),(500,"传输失败"),(200,"响应异常")]:
        fetch, parse = Mock(return_value={"status":code,"text":"  "}), Mock()
        events = []
        assert w.route(fetch,parse,"T3",2,events) == {"state":label}
        fetch.assert_called_once_with()
        parse.assert_not_called()
        assert events == [{"attempt":1,"code":code}]


def test_scope(w):
    for key,intent,label in [(None,"return","待澄清"),("B1","unknown","范围不符"),
                             ("B1","return","范围不符"),("A1","unknown","待澄清")]:
        parse = Mock(return_value=dict(order_id=key,intent=intent,needs_callback=False))
        fetch = Mock(return_value={"status":200,"text":"private"})
        assert w.route(fetch,parse,"A1",2,[]) == {"state":label}
        fetch.assert_called_once_with()
        parse.assert_called_once_with("private")
    for error in ["缺字段","格式","重复键","字段非法","private"]:
        events = []
        fetch = Mock(return_value={"status":200,"text":"private"})
        parse = Mock(side_effect=ValueError(error))
        label = "字段非法" if error == "private" else error
        assert w.route(fetch,parse,"A1",2,events) == {"state":label}
        assert events == [{"attempt":1,"code":200}]
        fetch.assert_called_once_with()
        parse.assert_called_once_with("private")
