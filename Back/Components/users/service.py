import fastapi as fa
from . import model
from Components.tokens.model import Token
from ..tokens.service import TokensService, getTokensService
import pwdlib
from .schemas import UserUpdate, UserLogin
from database.database import *

User = model.User

hasher = pwdlib.PasswordHash.recommended()

def getUsersService(
    session: AsyncSession = fa.Depends(getSession),
    tokensService: TokensService = fa.Depends(getTokensService)
    ):
    return UsersService(session, tokensService)

class UsersService:
    def __init__(self, session, tokensService):
        self.session = session
        self.tokensService = tokensService

    async def root(self, limit: int = 50):
        if limit <= 0: raise fa.HTTPException(status_code=400)
        if limit > 100: raise fa.HTTPException(status_code=400)

        result = await self.session.scalars(select(User))
        users = result.all()
        return users

    async def getById(
        self,
        userId: str, 
        legacy = False,
        raiseException = True
        ):
        user = await self.session.get(User, userId)

        if user: return user

        if legacy: return False
        if raiseException: raise fa.HTTPException(status_code=404)

    async def getByName(self, userName: str, legacy = False, raiseException = True):
        user = await self.session.scalars(
            select(User).where(User.name == userName)
        )
        user = user.one_or_none()
        if user: return user

        if legacy: return False
        if raiseException: raise fa.HTTPException(status_code=404)

    async def getMe(self, req: fa.Request):
        user = await self.getById(req.state.userId)
        return user

    async def universalGet (self, value: str):
        result = await self.getById(value, raiseException = False) or await self.getByName(value, raiseException = False)
        if result: return result
        raise fa.HTTPException(status_code=404)

    async def create(self, data: UserUpdate, res: fa.Response):
        data = data.model_dump()

        if await self.getByName(data["name"], True):
            raise fa.HTTPException(status_code=409, detail = "Already exists")
        
        user = model.User.create(data["name"], hasher.hash(data["password"]))

        self.session.add(user)
        await self.session.commit()
        await self.session.refresh(user)

        token = await self.tokensService.create(user.id)

        res.set_cookie(key="token", value=token)

        return user

    async def login(self, data: UserLogin, res: fa.Response):
        data = data.model_dump()
        user = await self.getByName(data["name"])

        if not hasher.verify(data["password"], user.password): 
            raise fa.HTTPException(status_code=403)

        token = await self.tokensService.create(user.id)

        res.set_cookie(key="token", value=token)
        return token

    async def authHandler (self, type: str, req: fa.Request, res: fa.Response):
        if type == "register": return await self.create(req, res)
        if type == "login": return await self.login(req, res)


    async def patch(self, data: UserPatch, req: fa.Request):
        data = data.model_dump()
        user = await self.getById(req.state.userId)
        userByName = await self.getByName(data.get("name"), raiseException=False, legacy=True)

        if user.id != req.state.userId: raise fa.HTTPException(status_code=403)
        if userByName: userByName = userByName.name
        if userByName and userByName != user.name:
            raise fa.HTTPException(status_code=409)
        
        if data.get("password") != None:
            if hasher.verify(data["password"], user.password):
                data.pop("password")
            else:
                data["password"] = hasher.hash(data["password"])

        if user.update(data):
            await self.session.commit()
            await self.session.refresh(user)

        print(str(req.cookies.get("token")))
        return user

    async def delete(self, deletingWhat, req: fa.Request):
        user = await self.getById(req.state.userId)

        if user.id != req.state.userId: raise fa.HTTPException(status_code=403)

        if deletingWhat == "tokens":
            await self.session.execute(
                delete(Token).where(Token.userId == user.id)
            )
            await self.session.commit()
            return fa.Response(status_code=204)

        if deletingWhat == "user":
            await self.session.delete(user)
            await self.session.commit()
            return fa.Response(status_code=204)

        await self.session.commit()

        raise fa.HTTPException(status_code=404, detail="Wrong deleting type")