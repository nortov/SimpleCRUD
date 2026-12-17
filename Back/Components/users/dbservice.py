import database.database as db

class UsersDbService:
    def __init__(self, session, model):
        self.session = session
        self.model = model

    async def getAll (self, limit):
        return self.session.query(self.model).limit(limit).all()

    async def getById (self, userId):
        return self.session.query(self.model).filter_by(id = userId).first()

    async def getByName (self, userName):
        return self.session.query(self.model).filter_by(name = userName).first()

    async def create (self, user):
        self.session.add(user)
        self.session.commit()
        self.session.refresh(user)
        return user

    async def update (self, user):
        self.session.commit()
        self.session.refresh(user)
        

    async def delete (self, user):
        self.session.delete(user)
        self.session.commit()