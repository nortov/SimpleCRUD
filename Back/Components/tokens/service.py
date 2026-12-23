import fastapi as fa
import uuid
from . import model
from database.database import *
from .dbService import TokensDbService

Token = model.Token

def getTokensService(
    session: AsyncSession = fa.Depends(getSession)
    ):
    return TokensService(session)

class TokensService:
    def __init__(self, session):
        self.session = session
        self.dbService = TokensDbService(self.session, Token)

    async def root(self):
        return await self.dbService.getAll()

    async def getByUserId(self, userId: str):
        token = await self.dbService.getByUserId(userId)
        if token: return token

        raise fa.HTTPException(status_code=404)
        
    async def getByToken(self, token: str, returns404 = False):
        token = await self.dbService.getByToken(token)
        if token: return token.userId
        
        if returns404: raise fa.HTTPException(status_code=404)
        return False

    async def create(self, userId):
        token = model.Token.create(userId)
        await self.dbService.create(token)
        return token.token

    async def delete(self, userId):
        tokens = self.getByUserId(userId)
        await self.dbService.delete(tokens)

        session.commit()