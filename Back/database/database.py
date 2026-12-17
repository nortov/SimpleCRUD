import sqlite3
from sqlalchemy import *
from sqlalchemy.orm import *

Base = declarative_base()
engine = create_engine("sqlite:///crud.db")
Session = sessionmaker(bind=engine)
session = Session()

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