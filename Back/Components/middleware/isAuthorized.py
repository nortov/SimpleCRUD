import fastapi as fa
from ..users.service import tokensService

async def isAuthorized(req: fa.Request):
    tokenOne = req.cookies.get("token") or req.headers.get("authorization")

    uid = await tokensService.getByToken(tokenOne)
    print(uid)
    
    if not tokenOne or not uid:
        raise fa.HTTPException(status_code=401)

    req.state.userId = uid