"""
    This file facilitates sending user requests to the AI model 
    and transmitting the processed outputs to the bot.
"""

from ..search import SendQueryDigikala
from typing import Any
from ...config import SEND_REQUEST_BOT_URL

class MessageHandlerBot(SendQueryDigikala):
    
    def __init__(self):
        super().__init__()
        
    async def send_message_bot(self, chat_id: str, message: str, message_id: str | None = None) -> Any:
        """Send processed user request results back to the user via the bot."""
        
        url = SEND_REQUEST_BOT_URL
        
        # Determine the number of characters in the response.
        MAX_LEN = 3000
        
        if len(message) <= MAX_LEN:
            payload = {
                "chat_id": chat_id,
                "text": message,
            }
            if message_id:
                payload["reply_to_message_id"] = message_id
            
            # Send the response to the bot.
            return await self.send_request(
                method="POST",
                url=url,
                endpoint="sendMessage",
                headers=None,
                params=None,
                json=payload
            )
            
        # Splits the message into smaller chunks with a maximum length of MAX_LEN.
        chunks = [message[i:i + MAX_LEN] for i in range(0, len(message), MAX_LEN)]
        
        last_id = message_id

        for chunk in chunks:
            params = {
                "chat_id": chat_id,
                "text": chunk,
            }
            if last_id:
                params["reply_to_message_id"] = last_id

        
            response = await self.send_request(
                method="POST",
                url=url,
                endpoint="sendMessage",
                headers=None,
                params=None,
                json=params
            )
            
            # Update the last sent message_id to chain replies; ignore errors if the response structure is unexpected.
            try:
                last_id = response["result"]["message_id"]
            except Exception:
                pass

        return True