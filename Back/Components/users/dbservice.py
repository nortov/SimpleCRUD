import database.database as db


db = db.DataBase("users", "users.db")

db.init_db("""
    CREATE TABLE IF NOT EXISTS users (
        id TEXT PRIMARY KEY,
        name TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        createdAt TEXT DEFAULT CURRENT_TIMESTAMP,
        updatedAt TEXT DEFAULT CURRENT_TIMESTAMP
    )
""")

class UsersDbService:
    def __init__(self, db):
        self.db = db

    async def getAll (self):
        return await self.db.fastExec("""
            SELECT * FROM USERS
        """, returnsOneValue=False)

    async def getById (self, id):
        return await self.db.fastExec("""
            SELECT * FROM USERS
            WHERE id = ?
        """, (id,))

    async def getByName (self, name):
        return await self.db.fastExec("""
            SELECT * FROM USERS
            WHERE LOWER(name) = LOWER(?)
        """, (name,))

    async def create (self, user):
        return await self.db.fastExec(
            """
            INSERT INTO users (id, name, password)
            VALUES (?, ?, ?)
            """,
            (str(user.id), user.name, user.password), True
        )

    async def update (self, user):
        return await self.db.fastExec(
            """
            UPDATE USERS
            SET name = ?,
            password = ?,
            updatedAt = CURRENT_TIMESTAMP
            WHERE id = ?
            """,
            (user.name, user.password, user.id), True
        )
    async def delete (self, user):
        return await self.db.fastExec("""
            DELETE FROM USERS
            WHERE id = ?
        """, (user.id,), needCommit=True)