from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.models import User, SubToken, Key


async def get_user_by_token(session, token):
    stmt = (select(User).options(selectinload(User.keys)).where(User.sub_tokens.any(SubToken.token_text == token)))
    result = await session.execute(stmt)
    return result.scalar_one_or_none()


def build_subscription(user):
    return "\n".join(k.key_text for k in user.keys)
