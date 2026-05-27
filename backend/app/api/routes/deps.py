from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.core.security import decode_access_token
from app.core.database import get_database

# HTTPBearer looks for "Authorization: Bearer <token>" in the request header
security = HTTPBearer()


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db=Depends(get_database),
):
    """
    Reusable dependency that protects any route.
    
    How to use it in a route:
        @router.get("/protected")
        async def protected_route(user = Depends(get_current_user)):
            return {"message": f"Hello {user['name']}"}
    
    FastAPI will:
    1. Extract the Bearer token from the Authorization header
    2. Call this function
    3. If it raises HTTPException, return 401 to the client
    4. If it succeeds, pass the user object to your route function
    """
    token = credentials.credentials  # The actual token string
    payload = decode_access_token(token)
    
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token is invalid or has expired. Please log in again.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    user_id = payload.get("sub")
    if not user_id:
        raise HTTPException(status_code=401, detail="Token payload is malformed.")
    
    user = await db["users"].find_one({"_id": user_id})
    if not user:
        raise HTTPException(status_code=401, detail="User account not found.")
    
    return user


async def require_admin(current_user=Depends(get_current_user)):
    """
    Extra layer — only admins can use routes that depend on this.
    
    Usage:
        @router.delete("/crime/{id}")
        async def delete_crime(admin = Depends(require_admin)):
            ...
    """
    if current_user.get("role") != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="This action requires admin privileges."
        )
    return current_user