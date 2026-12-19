import fastapi as fa
from .service import UsersService, getUsersService
from ..middleware.isAuthorized import isAuthorized
from .schemas import UserPublic, UserUpdate, UserLogin

router = fa.APIRouter()

@router.get("/", response_model=list[UserPublic])
async def root(
    limit: int = 50,
    service: UsersService = fa.Depends(getUsersService)
):
    return await service.root(limit)

@router.get(
    "/me",
    response_model=UserPublic,
    dependencies=[fa.Depends(isAuthorized)])
async def getMe(
    req: fa.Request,
    service: UsersService = fa.Depends(getUsersService)
):
    return await service.getMe(req)

@router.post("/post/register", response_model=UserPublic)
async def create(
    service: UsersService = fa.Depends(getUsersService),
    data: UserUpdate = "IDINAHUIPYTHON",
    res: fa.Response = "IDINAHUIPYTHON"
    ):
    return await service.create(data, res)

@router.post("/post/login")
async def create(
    service: UsersService = fa.Depends(getUsersService),
    data: UserLogin = "IDINAHUIPYTHON",
    res: fa.Response = "IDINAHUIPYTHON"
    ):
    return await service.login(data, res)

@router.get("/{value}", response_model=UserPublic)
async def universalGet(
    value: str,
    service: UsersService = fa.Depends(getUsersService)
):
    return await service.universalGet(value)

@router.patch("/", response_model=UserPublic, dependencies=[fa.Depends(isAuthorized)])
async def patch(
    service: UsersService = fa.Depends(getUsersService),
    data: UserUpdate = "IDINAHUIPYTHON",
    req: fa.Request = "IDINAHUIPYTHON"
    ):
    return await service.patch(data, req)

@router.delete("/d/{deletingWhat}", dependencies=[fa.Depends(isAuthorized)])
async def delete(
    service: UsersService = fa.Depends(getUsersService),
    deletingWhat: str = "IDINAHUIPYTHON",
    req: fa.Request = "IDINAHUIPYTHON"
    ):
    return await service.delete(deletingWhat, req)