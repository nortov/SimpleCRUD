import database.database as db

db = db.DataBase("tokens", "tokens.db")

db.init_db("""
    CREATE TABLE IF NOT EXISTS tokens (
        token TEXT PRIMARY KEY,
        userId TEXT NOT NULL
    );
""")

class TokensDbService:
    def __init__(self, db):
        self.db = db

    async def getAll (self):
        return await self.db.fastExec(
        """
            SELECT * FROM TOKENS
        """, returnsOneValue=False)

    async def getByUserId (self, userId):
        return await self.db.fastExec("""
            SELECT * FROM TOKENS
            WHERE userId = ?
        """, (userId,), returnsOneValue=False)

    async def getByToken (self, token):
        return await self.db.fastExec("""
            SELECT userId FROM tokens
            WHERE token = ?
        """, (token,))

    async def create (self, token, userId):
        tokenRes = await self.db.fastExec("""
            INSERT INTO tokens (token, userId) 
            VALUES (?, ?)
        """, (token.token, userId), True)
        return tokenRes
    
    async def delete (self, userId):
        return await self.db.fastExec("""
            DELETE FROM tokens
            WHERE userId = ?
        """, (userId,), True)