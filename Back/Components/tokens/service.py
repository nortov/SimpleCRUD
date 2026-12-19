import fastapi as fa
import uuid
from . import model
from database.database import *

Token = model.Token

def getTokensService(
    session: AsyncSession = fa.Depends(getSession)
    ):
    return TokensService(session)

class TokensService:
    def __init__(self, session):
        self.session = session

    async def root(self):
        result = await self.session.scalars(select(Token))
        tokens = result.all()
        return tokens

    async def getByUserId(self, userId: str):
        token = await self.session.scalars(
            select(Token).where(Token.userId == userId)
        )
        if token: return token.one_or_none

        raise fa.HTTPException(status_code=404)
        
    async def getByToken(self, token: str, returns404 = False):
        token = await self.session.get(Token, token)
        if token: return token.userId
        
        if returns404: raise fa.HTTPException(status_code=404)
        return False

    async def create(self, userId):
        token = model.Token.create(userId)
        self.session.add(token)
        await self.session.commit()
        return token.token

    async def delete(self, userId):
        tokens = await self.getByUserId(userId)

        for token in tokens:
            await self.session.delete(token)

        await self.session.commit()