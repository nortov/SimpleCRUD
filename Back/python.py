import fastapi as fa
import fastapi.middleware.cors
from Components.users.router import router
from database.database import *

def main(
    dropDbWhenStarts: bool = False, 
    cors: bool = True, 
    originsCors: list = ["http://localhost:5173"]
    ):
    app = fa.FastAPI()
    
    if dropDbWhenStarts: Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    if cors: app.add_middleware(
        fa.middleware.cors.CORSMiddleware,
        allow_origins = originsCors,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"]
    )

    app.include_router(router, prefix="/api/users")
    return app

app = main(dropDbWhenStarts=False, cors=True)