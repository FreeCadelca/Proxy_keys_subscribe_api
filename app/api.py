import base64

from fastapi import FastAPI
from fastapi import HTTPException
from fastapi.responses import Response

from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.db import Session
from app.services import (
    get_user_by_token,
    build_subscription
)

app = FastAPI(title="VPN Subscription API")


@app.get("/sub/{token}")
async def sub(token: str):
    async with Session() as session:
        user = await get_user_by_token(session, token)
        if not user:
            raise HTTPException(404)
        profile = build_subscription(user)
        return Response(
            content=profile,
            media_type="text/plain",
            headers={
                "Cache-Control":"no-store",
                "Profile-Title":user.nickname,
                "Profile-Update-Interval":"24"
            }
        )