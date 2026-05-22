from ...utils import ClientSendRequest
from ...config import SEND_REQUEST_BOT_URL
import xlsxwriter
from typing import Any, List, Dict

class FileProducts(ClientSendRequest):
    
    def __init__(self):
        super().__init__()
    
    async def create_file_products(self, products_list: List[Dict[str, Any]], file_name: str, chat_id: int) -> Any:
        """Create an Excel file from products list and send it to the user."""
        
        file_path = f"{file_name}.xlsx"
        workbook_file = xlsxwriter.Workbook(file_path)
        sheet = workbook_file.add_worksheet("Products")

        headers = ["نام محصول", "قیمت", "فروشنده", "گارانتی", "آدرس تصویر"]
        for col, header in enumerate(headers):
            sheet.write(0, col, header)

        counter = 1
        for product in products_list:
            title = product.get("title_fa", "")
            price = product.get("default_variant", {}).get("price", {}).get("selling_price", 0)
            seller = product.get("default_variant", {}).get("seller", {}).get("title", "")
            warranty = product.get("default_variant", {}).get("warranty", {}).get("title_fa", "")

            urls = product.get("images", {}).get("main", {}).get("url")
            img = ""
            if isinstance(urls, list) and urls:
                img = urls[0]
            elif isinstance(urls, str):
                img = urls

            sheet.write(counter, 0, title)
            sheet.write_number(counter, 1, price)
            sheet.write(counter, 2, seller)
            sheet.write(counter, 3, warranty)
            sheet.write(counter, 4, img)

            counter += 1

        workbook_file.close()
        
        await self.send_file_to_bot(file_path, chat_id)
        
    async def send_file_to_bot(self, file_products: str, chat_id: int) -> Any:
        """Send the generated file to the user via bot."""
        
        url = SEND_REQUEST_BOT_URL
        
        # To send a file to the specified user using the chat id.
        data = {"chat_id": chat_id}
    
        # Creating a file and sending it to the bot.
        with open(file_products, "rb") as f:
            files = {"document": f}
            response = await self.send_request(
                method="POST", 
                endpoint="sendDocument", 
                url=url, 
                headers=None, 
                params=None, 
                json=None, 
                data=data, 
                files=files
            )
        
        print("Send file response:", response)
