from datetime import datetime
from database.database import *
import uuid

class Token(Base):
    __tablename__ = "tokens"

    token = Column(String, primary_key=True)
    userId = Column(String, ForeignKey("users.id"))

    user = relationship(
        "User",
        back_populates="tokens",
    )

    @classmethod
    def create (cls, userId: str):
        return cls(token=str(uuid.uuid8()), userId=userId)

    # # def update (self, data):
    # #     canBeEdited = []

    # #     for key in data:
    # #         if key in canBeEdited: setattr(self, key, data[key])
    # #     return self

    # def updatedAtUpdate (self):
    #     self.updatedAt = datetime.now().strftime("%d.%m.%Y %H:%M:%S")

    # def register (self, howMany = 1, updateUpdatedAt = True):
    #     token = str(uuid.uuid8())

    #     if updateUpdatedAt: self.updatedAtUpdate()

    #     if howMany > 1: 
    #         for i in range(howMany):
    #             self.tokens.append(str(uuid.uuid8()))
    #         return self.tokens

    #     self.tokens.append(token)
    #     return token

    # def reset (self, updateUpdatedAt = True):
    #     self.tokens = []

    #     if updateUpdatedAt: self.updatedAtUpdate()

    #     return self