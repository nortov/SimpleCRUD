import fastapi as fa

def isAuthorized(req: fa.Request):
    token = req.headers.get("Authorization")

    if not token:
        raise fa.HTTPException(status_code=401)