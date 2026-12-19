import sqlite3
from sqlalchemy import *
from sqlalchemy.orm import *
from sqlalchemy.ext.asyncio import *

Base = declarative_base()
engine = create_async_engine("sqlite+aiosqlite:///crud.db")
Session = async_sessionmaker(
    bind=engine,
    expire_on_commit=False)

async def getSession():
    async with Session() as session:
        yield session

async def initDb(dropDbWhenStarts: bool = False):
    async with engine.begin() as conn:
        if dropDbWhenStarts:
            await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)

# снизу легаси хуйня если она тебе надо то свапни ветку потому что тут она тебе не надо

# class DataBase:
#     def __init__(self, dbName = "database", fileName = "filename.db"):
#         self.dbName = dbName
#         self.fileName = fileName

#     def get_db(self):
#         conn = sqlite3.connect(self.fileName)
#         conn.row_factory = sqlite3.Row
#         return conn

#     def init_db(self, schema):
#         conn = self.get_db()

#         conn.execute(schema)

#         conn.commit()
#         conn.close()

#     def fastExec(self, req, reqTuple = (), needCommit = False, returnsOneValue = True):
#         conn = self.get_db()

#         exec = conn.execute(req, reqTuple)
#         if needCommit: conn.commit()

#         if returnsOneValue: exec = exec.fetchone()
#         else: exec = [dict(row) for row in exec.fetchall()]

#         conn.close()
#         return exec