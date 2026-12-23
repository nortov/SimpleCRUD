import database.database as db
from database.database import *
from . import model

User = model.User

class UsersDbService:
    def __init__(self, session):
        self.session = session

    async def getAll (self):
        result = await self.session.scalars(select(User))
        users = result.all()
        return users

    async def getById (self, userId):
        user = await self.session.get(User, userId)

        if user: return user

    async def getByName (self, userName):
        user = await self.session.scalars(
            select(User).where(User.name == userName)
        )
        user = user.one_or_none()
        if user: return user

    async def create (self, user):
        self.session.add(user)
        await self.session.commit()
        await self.session.refresh(user)
        return user

    async def update (self, user):
        await self.session.commit()
        await self.session.refresh(user)
        

    async def delete (self, user):
        await self.session.delete(user)
        await self.session.commit()