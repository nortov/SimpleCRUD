import fastapi as fa
from ..tokens.service import TokensService, getTokensService

async def isAuthorized(
    req: fa.Request,
    res: fa.Response,
    tokensService: TokensService = fa.Depends(getTokensService)):
    tokenOne = req.cookies.get("token") or req.headers.get("authorization")

    if not tokenOne:
        raise fa.HTTPException(status_code=401)

    uid = await tokensService.getByToken(tokenOne)
    
    if not uid:
        raise fa.HTTPException(status_code=401)

    req.state.userId = uid