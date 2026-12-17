import fastapi as fa
import uuid
from . import model
from database.database import DataBase as db
from .dbservice import TokensDbService

class TokensService:
    def __init__(self, db):
        self.dbService = TokensDbService(db)

    async def root(self):
        return await self.dbService.getAll()

    async def getByUserId(self, userId: str):
        tokens = await self.dbService.getByUserId(userId)
        if tokens: return tokens

        raise fa.HTTPException(status_code=404)
        
    async def getByToken(self, token: str):
        result = await self.dbService.getByToken(token)
        return result["userId"] if result else None

    async def create(self, userId):
        token = model.Token.create()
        await self.dbService.create(token, userId)
        return token.token

    async def delete(self, userId):
        await self.dbService.delete(userId)