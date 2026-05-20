"""FastAPI dependencies.

Shared dependency injection for routes and middleware.
"""

from fastapi import Request


async def get_optional_user(request: Request) -> dict | None:
    """Return the current authenticated user, or None.

    Stub — replaced with real auth logic in a feature ticket.
    """
    if hasattr(request.state, "user"):
        return request.state.user
    return None
