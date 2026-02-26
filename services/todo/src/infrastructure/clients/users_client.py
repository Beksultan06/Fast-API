from uuid import UUID

import httpx


class UsersServiceClient:
    def __init__(self, base_url: str, timeout: float = 3.0) -> None:
        self._base_url = base_url.rstrip("/")
        self._timeout = timeout

    async def user_exists(self, user_id: UUID) -> bool:
        url = f"{self._base_url}/api/v1/users/{user_id}"
        async with httpx.AsyncClient(timeout=self._timeout) as client:
            response = await client.get(url)
        if response.status_code == 404:
            return False
        response.raise_for_status()
        return True
