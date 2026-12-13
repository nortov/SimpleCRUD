import fastapi as fa
import fastapi.middleware.cors
import database.database as db
from Components.users.router import router
db = db.DataBase("users", "users.db")

app = fa.FastAPI()

app.add_middleware(
    fa.middleware.cors.CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(router, prefix="/api/users")