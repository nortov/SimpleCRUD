import aiosqlite
import sqlite3

class DataBase:
    def __init__(self, dbName = "database", fileName = "filename.db"):
        self.dbName = dbName
        self.fileName = fileName

    async def get_db(self):
        conn = await aiosqlite.connect(self.fileName)
        conn.row_factory = aiosqlite.Row
        return conn

    def init_db(self, schema):
        conn = sqlite3.connect(self.fileName)
        try:
            conn.execute(schema)

            conn.commit()
        finally:
            conn.close()

    async def fastExec(self, req, reqTuple = (), needCommit = False, returnsOneValue = True):
        conn = await self.get_db()
        try:
            exec = await conn.execute(req, reqTuple)
            if needCommit: await conn.commit()

            if returnsOneValue: exec = await exec.fetchone()
            else: exec = [dict(row) for row in await exec.fetchall()]
        finally:
            await conn.close()
        return exec

GlobalDB = DataBase("crud", "crud.db")