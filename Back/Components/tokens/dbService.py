import database.database as db

class TokensDbService:
    def __init__(self, session, model):
        self.session = session
        self.model = model

    async def getAll (self):
        result = await self.session.scalars(select(Token))
        tokens = result.all()
        return tokens

    async def getByUserId (self, userId):
        result = await self.session.scalars(
            select(Token).where(Token.userId == userId)
        )
        if result: return result.all()

        raise fa.HTTPException(status_code=404)

    async def getByToken (self, token):
        token = await self.session.get(Token, token)
        if token: return token.userId
        
        if returns404: raise fa.HTTPException(status_code=404)
        return False

    async def create (self, token):
        self.session.add(token)
        await self.session.commit()
    
    async def delete (self, tokens):
        for token in tokens:
            await self.session.delete(token)

        await self.session.commit()