import fastapi as fa
import uuid
from . import model
from ..tokens.service import TokensService
import pwdlib
from .schemas import UserCreate, UserLogin, UserPatch
import database.database as db
from .dbservice import UsersDbService

tokensService = TokensService([])
hasher = pwdlib.PasswordHash.recommended()

db = db.DataBase("users", "users.db")

db.init_db("""
    CREATE TABLE IF NOT EXISTS users (
        id TEXT PRIMARY KEY,
        name TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        createdAt TEXT DEFAULT CURRENT_TIMESTAMP,
        updatedAt TEXT DEFAULT CURRENT_TIMESTAMP
    )
""")

class UsersService:
    def __init__(self, users, db):
        self.users = users
        self.db = db
        self.dbService = UsersDbService(db)

    async def root(self):
        return await self.dbService.getAll()

    async def getById(self, id: str, legacy = False, raiseException = True):
        user = await self.dbService.getById(id)

        if user: return model.User.newInit(user)

        if legacy: return False
        if raiseException: raise fa.HTTPException(status_code=404)

    async def getByName(self, name: str, legacy = False, raiseException = True):
        user = await self.dbService.getByName(name)
        
        if user: return model.User.newInit(user)

        if legacy: return False
        if raiseException: raise fa.HTTPException(status_code=404)

    async def getMe(self, req: fa.Request):
        return await self.getById(req.state.userId)

    async def universalGet (self, value: str):
        result = await self.getById(value, raiseException = False) or await self.getByName(value, raiseException = False)
        if result: return result
        raise fa.HTTPException(status_code=404)

    async def create(self, data: UserCreate, res: fa.Response):
        data = data.model_dump()

        if self.getByName(data["name"], True):
            raise fa.HTTPException(status_code=409, detail = "Already exists")
        
        user = model.User.create(data["name"], hasher.hash(data["password"]))

        await self.dbService.create(user)

        token = tokensService.create(user.id)

        res.set_cookie(key="token", value=token)

        return await self.getById(user.id)

    async def login(self, data: UserLogin, res: fa.Response):
        data = data.model_dump()
        user = await self.getByName(data["name"])

        if not hasher.verify(data["password"], user.password): 
            raise fa.HTTPException(status_code=403)

        token = tokensService.create(user.id)

        res.set_cookie(key="token", value=token)
        return token

    async def authHandler (self, type: str, req: fa.Request, res: fa.Response):
        if type == "register": return await self.create(req, res)
        if type == "login": return await self.login(req, res)


    async def patch(self, req: fa.Request, data: UserPatch):
        data = data.model_dump()
        user = await self.getById(req.state.userId)

        if user.id != req.state.userId: raise fa.HTTPException(status_code=403)

        if data.get("password") != None:
            if hasher.verify(data["password"], user.password):
                data.pop("password")
            else:
                data["password"] = hasher.hash(data["password"])

        if user.update(data):
            await self.dbService.update(user)

        print(str(req.cookies.get("token")))
        return await self.getById(req.state.userId)

    async def delete(self, deletingWhat, req: fa.Request):
        user = await self.getById(req.state.userId)

        if user.id != req.state.userId: raise fa.HTTPException(status_code=403)

        if deletingWhat == "tokens":
            tokensService.delete(user.id)
            return fa.Response(status_code=204)

        if deletingWhat == "user":
            await self.dbService.delete(user)
            tokensService.delete(user.id)
            return fa.Response(status_code=204)

        raise fa.HTTPException(status_code=404, detail="Wrong deleting type")