from datetime import datetime
import uuid
from sqlalchemy import *
from sqlalchemy.orm import *
from database.database import *

class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True)
    name = Column(String, unique=True)
    password = Column(String)
    createdAt = Column(DateTime, server_default=func.now())
    updatedAt = Column(DateTime, server_default=func.now(), onupdate=func.now())

    tokens = relationship(
        "Token",
        back_populates="user",
        cascade="all, delete-orphan"
    )

    @classmethod
    def create (cls, name, password):
        return cls(
            id=str(uuid.uuid8()),
            name=name,
            password=password)

    def updatedAtUpdate (self):
        self.updatedAt = datetime.now().strftime("%d.%m.%Y %H:%M:%S")

    def update (self, data, updateUpdatedAt = True, returnsUser = False):
        canBeEdited = ["name", "password"]
        changed = False
        
        for key in data:
            if key in canBeEdited and data[key] != None:
                if getattr(self, key) != data[key]: changed = True
                setattr(self, key, data[key])

        if returnsUser: return self       
        return changed

    def toPublic(self):
        dodgeList = ["password"]
        result = {}

        for key, value in vars(self).items(): 
            if key not in dodgeList:
                result[key] = value
        
        return result