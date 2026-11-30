import asyncio
import httpx
from pydantic import ValidationError
from fetcher.models import UserProfile

async def fetch_single_user(client: httpx.AsyncClient, base_url: str,user_id: int) -> UserProfile|None:
    url=f"{base_url}/users/{user_id}"
    try:
        response=await cilent.get(url,timeout=5.0)
        response.raise_for_status()
        raw_data=response.json()

        return UserProfile(**raw_data)

    except httpx.HTTPError as error:
        print(f"[Network Error] Could not fetch user {user_id}: {error}")
        return None
    except ValidationError as error:
        print(f"[Data Error] User {user_id} had invalid data format: {error}")
        return None


async def fetch_multiple_users(base_url:str,user_ids:list[int])->list[UserProfile]:
    async with httpx.AsyncClient() as client:
        tasks=[fetch_single_user(client,base_url,uid) for uid in user_ids]
        results = await asyncio.gather(*tasks)

        vaild_users = [user for user in results if user is not None]
        return vaild_users


