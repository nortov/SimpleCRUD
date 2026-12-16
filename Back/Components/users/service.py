import fastapi as fa
from . import model
from ..tokens.service import TokensService
import pwdlib
from .schemas import UserCreate, UserLogin, UserPatch
import database.database as db
from sqlalchemy import *
from sqlalchemy.orm import *

Base = declarative_base()
engine = create_engine("sqlite:///users.db")
Session = sessionmaker(bind=engine)
session = Session()

User = model.User

Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)

tokensService = TokensService([])
hasher = pwdlib.PasswordHash.recommended()

class UsersService:
    def __init__(self, users):
        self.users = users

    def root(self):
        return session.query(User).all()

    def getById(self, userId: str, legacy = False, raiseException = True):
        user = session.query(User).filter_by(id = userId).first()

        if user: return user

        if legacy: return False
        if raiseException: raise fa.HTTPException(status_code=404)

    def getByName(self, userName: str, legacy = False, raiseException = True):
        user = session.query(User).filter_by(name = userName).first()
        
        if user: return user

        if legacy: return False
        if raiseException: raise fa.HTTPException(status_code=404)

    def getMe(self, req: fa.Request):
        return self.getById(req.state.userId)

    def universalGet (self, value: str):
        result = self.getById(value, raiseException = False) or self.getByName(value, raiseException = False)
        if result: return result
        raise fa.HTTPException(status_code=404)

    async def create(self, data: UserCreate, res: fa.Response):
        data = data.model_dump()

        if self.getByName(data["name"], True):
            raise fa.HTTPException(status_code=409, detail = "Already exists")
        
        user = model.User.create(data["name"], hasher.hash(data["password"]))

        session.add(user)
        session.commit()
        session.refresh(user)

        tokensService.create(user.id)

        token = tokensService.create(user.id)

        res.set_cookie(key="token", value=token)

        return user

    async def login(self, data: UserLogin, res: fa.Response):
        data = data.model_dump()
        user = self.getByName(data["name"])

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
        user = self.getById(req.state.userId)
        userByName = self.getByName(data.get("name"), raiseException=False, legacy=True)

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
            session.commit()
            session.refresh(user)

        print(str(req.cookies.get("token")))
        return user

    async def delete(self, deletingWhat, req: fa.Request):
        user = self.getById(req.state.userId)

        if user.id != req.state.userId: raise fa.HTTPException(status_code=403)

        if deletingWhat == "tokens":
            tokensService.delete(user.id)
            return fa.Response(status_code=204)

        if deletingWhat == "user":
            session.delete(user)
            session.commit()
            tokensService.delete(user.id)
            return fa.Response(status_code=204)

        raise fa.HTTPException(status_code=404, detail="Wrong deleting type")