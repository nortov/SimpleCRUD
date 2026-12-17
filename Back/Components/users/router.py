import fastapi as fa
from .service import UsersService
from ..middleware.isAuthorized import isAuthorized
from .schemas import UserPublic
from database.database import *
from .model import User

users = []

router = fa.APIRouter()
usersService = UsersService(session, User)

router.add_api_route("/", usersService.root, methods=["GET"], response_model=list[UserPublic])
router.add_api_route("/me", usersService.getMe, methods=["GET"], dependencies=[fa.Depends(isAuthorized)], response_model=UserPublic)
router.add_api_route("/post/register", usersService.create, methods=["POST"], response_model=UserPublic)
router.add_api_route("/post/login", usersService.login, methods=["POST"])
router.add_api_route("/{value}", usersService.universalGet, methods=["GET"], response_model=UserPublic)
router.add_api_route("/", usersService.patch, methods=["PATCH"], dependencies=[fa.Depends(isAuthorized)], response_model=UserPublic)
router.add_api_route("/d/{deletingWhat}", usersService.delete, methods=["DELETE"], dependencies=[fa.Depends(isAuthorized)])