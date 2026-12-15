from datetime import datetime
import uuid
from sqlalchemy import *
from sqlalchemy.orm import *

Base = declarative_base()

class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True)
    name = Column(String, unique=True)
    password = Column(String)
    createdAt = Column(DateTime, server_default=func.now())
    updatedAt = Column(DateTime, server_default=func.now(), onupdate=func.now())

    def __init__ (self, id, name, password, createdAt, updatedAt):
        self.id = id
        self.name = name
        self.password = password
        self.createdAt = createdAt
        self.updatedAt = updatedAt

    @classmethod
    def newInit (cls, data):
        user = cls(
            data["id"],
            data["name"],
            data["password"],
            data["createdAt"],
            data["updatedAt"]
        )
        return user

    @classmethod
    def create (cls, name, password):
        return cls(str(uuid.uuid8()), name, password, datetime.now().strftime("%d.%m.%Y %H:%M:%S"), datetime.now().strftime("%d.%m.%Y %H:%M:%S"))

    def updatedAtUpdate (self):
        self.updatedAt = datetime.now().strftime("%d.%m.%Y %H:%M:%S")

    def update (self, data, updateUpdatedAt = True, returnsUser = False):
        canBeEdited = ["name", "password"]
        changed = False
        
        for key in data:
            if key in canBeEdited and data[key] != None:
                if getattr(self, key) != data[key]: changed = True
                setattr(self, key, data[key])

        if updateUpdatedAt and changed: self.updatedAtUpdate()

        if returnsUser: return self       
        return changed

    def toPublic(self):
        dodgeList = ["password"]
        result = {}

        for key, value in vars(self).items(): 
            if key not in dodgeList:
                result[key] = value
        
        return result