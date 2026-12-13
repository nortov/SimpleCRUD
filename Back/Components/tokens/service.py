import fastapi as fa
import uuid
from . import model
from database.database import DataBase as db

db = db("tokens", "tokens.db")

db.init_db("""
    CREATE TABLE IF NOT EXISTS tokens (
        token TEXT PRIMARY KEY,
        userId TEXT NOT NULL
    );
""")

class TokensService:
    def __init__(self, tokens = []):
        self.tokens = tokens

    async def root(self):
        return await db.fastExec("""
            SELECT * FROM USERS
        """, returnsOneValue=False)

    async def getByUserId(self, userId: str):
        tokens = await db.fastExec("""
            SELECT * FROM USERS
            WHERE userId = ?
        """, (userId,), returnsOneValue=False)
        if tokens: return tokens

        raise fa.HTTPException(status_code=404)
        
    async def getByToken(self, token: str):
        result = await db.fastExec("""
            SELECT userId FROM tokens
            WHERE token = ?
        """, (token,))
        return result["userId"] if result else None

    async def create(self, userId):
        token = model.Token.create()
        await db.fastExec("""
            INSERT INTO tokens (token, userId) 
            VALUES (?, ?)
        """, (token.token, userId), True)
        return token.token

    async def delete(self, userId):
        await db.fastExec("""
            DELETE FROM tokens
            WHERE userId = ?
        """, (userId,), True)