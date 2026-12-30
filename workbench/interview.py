from types import MappingProxyType
from fastapi import Depends, HTTPException
from workbench.harden import create
from workbench.identity import identity


def restricted(path,roles):
    permissions = MappingProxyType(roles)

    def writer(who=Depends(identity)):
        if permissions.get(who["user"])!="读写":
            raise HTTPException(403,"无写权限")
        return who

    return create(path,writer=writer)


if __name__=="__main__":
    from workbench.api_demo import drive
    print(drive(lambda p:restricted(p,{"lin":"读写","mei":"读写"})))
