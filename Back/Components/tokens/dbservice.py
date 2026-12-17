import database.database as db

class TokensDbService:
    def __init__(self, session, model):
        self.session = session
        self.model = model

    async def getAll (self):
        return self.session.query(self.model).all()

    async def getByUserId (self, userId):
        return self.session.query(self.model).filter_by(userId=userId).all()

    async def getByToken (self, token):
        return self.session.query(self.model).filter_by(token=token).first()

    async def create (self, token):
        self.session.add(token)
        self.session.commit()
    
    async def delete (self, tokens):
        for token in tokens:
            self.session.delete(token)

        self.session.commit()