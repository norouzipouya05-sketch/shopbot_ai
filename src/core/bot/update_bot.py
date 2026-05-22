"""This component uses a polling mechanism to continuously
   retrieve updates, detect new user messages, and dispatch
   them for processing."""
    
from ...config import SEND_REQUEST_BOT_URL
import asyncio

class UpdateBot():
    
    def __init__(self):
        
        from src.core.ai.ollama_client import MessageHandlerAi
        self.ai_handler = MessageHandlerAi()
        
        # Last update id for bot
        self.last_update_id = None
        
        # Existing update id 
        self.offset = 0
        
    async def poll_updates_bot(self):
        """Requested bot updates."""
        
        url = SEND_REQUEST_BOT_URL
        
        params = {
            "offset": self.offset,
            "timeout": 10
        }
        
        # Set the lastest update id after processing.
        if self.last_update_id is not None:
            params["offset"] = self.last_update_id + 1
            
        # Send a request to receive new updates.
        update_response = await self.ai_handler.send_request(method="GET", url=url, endpoint="getUpdates", headers=None ,params=params, json=None)
        
        # Check the request results to extract message_id, chat_id, and text.
        if not isinstance(update_response, dict):
            await asyncio.sleep(1)
            return
        
        updates = update_response.get("result", [])
        if not updates:
            return
        
        for update in updates:
            if not isinstance(update, dict):
                continue

            self.last_update_id = update.get("update_id", self.last_update_id)
            
            if "message" not in update:
                continue
            
            message = update["message"]
            
            if message.get("from", {}).get("is_bot"):
                continue

            message_id = message.get("message_id")
            message_text = message.get("text", "")
            chat_id = message.get("chat", {}).get("id", "")
            
            # Send data for processing user requests.
            await self.ai_handler.send_message_ai(message_id, message_text, chat_id)