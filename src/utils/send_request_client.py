"""This file sends requests to the bot and the
   model for processing and allows viewing the
   results of user requests.
"""
import httpx
from typing import Any, Mapping

class ClientSendRequest():
    
    def __init__(self):
        pass
        
    async def send_request(self, method: str, url: str, endpoint: str | None = None,
                           params: dict| None = None, json: dict | None = None, 
                           headers: dict | None=None, data: dict | None = None,
                           files: Mapping[str, Any] | None = None) -> Any:
        """ Send request to bot and AI model."""
        
        # Verify endpoint exists and add it to the URL.
        if endpoint:
            url = f"{url}/{endpoint.lstrip('/')}"
        
        # Send a request to the URL with an explicit timeout.
        async with httpx.AsyncClient(timeout=120) as client:
            response = await client.request(method, url, headers=headers, params=params, data=data, files=files, json=json)
            response.raise_for_status()
            return response.json()