import fastapi as fa
import uuid
from . import model
from database.database import *

fastExec = DataBase.fastExec

Token = model.Token

class TokensService:
    def __init__(self, tokens = []):
        self.tokens = tokens

    def root(self):
        return session.query(Token).all()

    def getByUserId(self, userId: str):
        token = session.query(Token).filter_by(userId=userId).all()
        if token: return token

        raise fa.HTTPException(status_code=404)
        
    def getByToken(self, token: str, returns404 = False):
        token = session.query(Token).filter_by(token=token).first()
        if token: return token.userId
        
        if returns404: raise fa.HTTPException(status_code=404)
        return False

    def create(self, userId):
        token = model.Token.create(userId)
        session.add(token)
        session.commit()
        return token.token

    def delete(self, userId):
        tokens = self.getByUserId(userId)

        for token in tokens:
            session.delete(token)

        session.commit()