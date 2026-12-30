from workbench.protocol import proposal, read


def test_pair(w):
    a = proposal("query_order","A7","x")
    assert read(a)["id"] == "x" and w.fresh([a])
    assert not w.fresh([a,a])


def test_shape(w):
    for msg in [None, {}, {"role":"assistant","tool_calls":[]},proposal("cancel","B2","a")]:
        assert not w.fresh([msg])

    a=proposal("query_order","A7","id")
    a["tool_calls"][0]["function"]["arguments"]="{}"
    assert not w.fresh([a])
