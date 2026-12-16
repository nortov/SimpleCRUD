import fastapi as fa
import fastapi.middleware.cors
from Components.users.router import router
from database.database import *

app = fa.FastAPI()

Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)

app.add_middleware(
    fa.middleware.cors.CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(router, prefix="/api/users")