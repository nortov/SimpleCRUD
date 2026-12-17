import fastapi as fa
from . import model
from ..tokens.service import TokensService
import pwdlib
from .schemas import UserCreate, UserLogin, UserPatch
from .dbservice import UsersDbService
from database.database import *
from ..tokens.model import Token

User = model.User

tokensService = TokensService(session, Token)
hasher = pwdlib.PasswordHash.recommended()

class UsersService:
    def __init__(self, session, model):
        self.dbService = UsersDbService(session, model)

    async def root(self, limit: int = 50):
        if limit <= 0: raise fa.HTTPException(status_code=400)
        if limit > 100: raise fa.HTTPException(status_code=400)
        return await self.dbService.getAll(limit)

    async def getById(self, userId: str, legacy = False, raiseException = True):
        user = await self.dbService.getById(userId)

        if user: return user

        if legacy: return False
        if raiseException: raise fa.HTTPException(status_code=404)

    async def getByName(self, userName: str, legacy = False, raiseException = True):
        user = await self.dbService.getByName(userName)
        
        if user: return user

        if legacy: return False
        if raiseException: raise fa.HTTPException(status_code=404)

    async def getMe(self, req: fa.Request):
        user = await self.getById(req.state.userId)
        for token in user.tokens:
            print(vars(token))
        return user

    async def universalGet (self, value: str):
        result = await self.getById(value, raiseException = False) or await self.getByName(value, raiseException = False)
        if result: return result
        raise fa.HTTPException(status_code=404)

    async def create(self, data: UserCreate, res: fa.Response):
        data = data.model_dump()

        if await self.getByName(data["name"], True):
            raise fa.HTTPException(status_code=409, detail = "Already exists")
        
        user = model.User.create(data["name"], hasher.hash(data["password"]))

        await self.dbService.create(user)

        token = tokensService.create(user.id)

        res.set_cookie(key="token", value=token)

        return user

    async def login(self, data: UserLogin, res: fa.Response):
        data = data.model_dump()
        user = await self.getByName(data["name"])

        if not hasher.verify(data["password"], user.password): 
            raise fa.HTTPException(status_code=403)

        token = await tokensService.create(user.id)

        res.set_cookie(key="token", value=token)
        return token

    async def authHandler (self, type: str, req: fa.Request, res: fa.Response):
        if type == "register": return await self.create(req, res)
        if type == "login": return await self.login(req, res)


    async def patch(self, req: fa.Request, data: UserPatch):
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
            await self.dbService.update(user)

        print(str(req.cookies.get("token")))
        return user

    async def delete(self, deletingWhat, req: fa.Request):
        user = await self.getById(req.state.userId)

        if user.id != req.state.userId: raise fa.HTTPException(status_code=403)

        if deletingWhat == "tokens":
            user.tokens.clear()
            session.commit()
            return fa.Response(status_code=204)

        if deletingWhat == "user":
            await self.dbService.delete(user)
            return fa.Response(status_code=204)

        session.commit()

        raise fa.HTTPException(status_code=404, detail="Wrong deleting type")