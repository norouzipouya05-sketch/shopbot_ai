from .send_file_products_bot import FileProducts
from ...config import DIGIKALA_SEARCH_URL
import re
from typing import Any, Dict, List

class SendQueryDigikala(FileProducts):
    def __init__(self):
        super().__init__()
    
    async def send_query_to_digikala(self, query: str, chat_id: int) -> List[Dict[str, Any]] | None:
        """Search for a product on digikala."""
        
        url = DIGIKALA_SEARCH_URL
        headers = {
            "User-Agent": "Mozilla/5.0",
            "Accept": "application/json",
            "X-Web-Client": "desktop",
            "X-Web-Client-Id": "web"
        }
        
        params = {
            "q": query, 
            "page": 1, 
            "rows": 20
        }
        
        digikala_response = await self.send_request(
            method="GET", 
            endpoint=None, 
            url=url, 
            headers=headers,
            params=params,
            json=None
        )
        
        file_name = re.sub(r"[^a-zA-Z0-9آ-ی_]", "_", query)
    
        products_list: List[Dict[str, Any]] = []

        if isinstance(digikala_response, dict):
            data_field = digikala_response.get("data")

            if isinstance(data_field, list):
                products_list = data_field

            elif isinstance(data_field, dict):
                products_field = data_field.get("products")

                if isinstance(products_field, list):
                    products_list = products_field
                elif isinstance(products_field, dict):
                    products_list = products_field.get("list", []) or []

        print("COUNT:", len(products_list))

        if not products_list:
            print("No products found!")
            return None
        
        await self.create_file_products(products_list, file_name, chat_id)

        return products_list
