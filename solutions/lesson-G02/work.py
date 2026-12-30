from workbench.parallel import build


def read(lag):
    out=build().invoke({"code":"A7","left":1,"lag":lag})
    return [out["summary"],out["left"]]
