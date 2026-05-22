from src.core.bot.message_handler import MessageHandlerBot
from ...config import SYSTEM_PROMPT, Gemma_MODEL_URL, get_analysis_prompt
from ..database import save_product, get_product_by_name, get_session
from typing import Any

class MessageHandlerAi(MessageHandlerBot):
    
    def __init__(self):
        super().__init__()
        self.last_products = {}
        self.save_permission = {}
        
    async def send_message_ai(self, message_id: int, message_text: str, chat_id: int | None = None) -> Any:
        """Send the user request to the AI model."""
        
        if message_text == "/start":
            welcome_text = (
                "سلام 👋\n"
                "من یه دستیار خرید هوشمند هستم.\n"
                "هر وقت درباره خرید یا جستجوی یک کالا صحبت کنی، "
                "من از داخل پیامت نام کالا رو استخراج می‌کنم و برات پیشنهاد می‌دم.\n"
                "مثلاً بگو: می‌خوام یه لپ‌تاپ لنوو برای برنامه‌نویسی بخرم."
            )
            await self.send_message_bot(chat_id, welcome_text, message_id)
            return
        
        
        full_prompt = f"{SYSTEM_PROMPT}\n\nکاربر:\n{message_text}"

        url = Gemma_MODEL_URL
        payload = {
            "model": "gemma3:1b",
            "prompt": full_prompt,
            "stream": False
        }

        ai_response = await self.send_request(
            method="POST",
            url=url,
            endpoint=None,
            headers=None,
            params=None,
            json=payload
        )
        
        message = ai_response.get("response", "The model returned no response.").strip()
        print("AI raw message:", message)
        
        query = ""
        simplified_results = []
        if message.startswith("/"):
            query = message[1:].strip()
            print("Extracted query:", query)

            digikala_products = await self.send_query_to_digikala(query, chat_id)

            if not digikala_products:
                await self.send_message_bot(chat_id, "هیچ محصولی برای این جستجو پیدا نشد.", message_id)
                return

            for product in digikala_products:
                simplified_results.append({
                    "title": product.get("title_fa", ""),
                    "price": product.get("default_variant", {}).get("price", {}).get("selling_price", 0),
                    "seller": product.get("default_variant", {}).get("seller", {}).get("title", ""),
                    "warranty": product.get("default_variant", {}).get("warranty", {}).get("title_fa", ""),
                    "image_url": product.get("images", {}).get("main", {}).get("url", ""),
                })
                
            self.last_products[chat_id] = {
                "query": query,
                "products": simplified_results
            }

            analysis_prompt = get_analysis_prompt(message_text, simplified_results)

            analysis_payload = {
                "model": "gemma3:1b",
                "prompt": analysis_prompt,
                "stream": False
            }

            ai_analysis = await self.send_request(
                method="POST",
                url=url,
                endpoint=None,
                headers=None,
                params=None,
                json=analysis_payload
            )

            analysis_message = ai_analysis.get("response", "The model returned no analysis.")
            await self.send_message_bot(chat_id, analysis_message, message_id)
            self.save_permission[chat_id] = True
            return
        
        if message == "save":
            if self.save_permission.get(chat_id):
                data = self.last_products.get(chat_id)
                if data:
                    with get_session() as session:
                        for product_data in data["products"]:
                            save_product(session, product_data, data["query"])
                self.save_permission[chat_id] = False
            return
        
        if message.startswith("#"):
            query_name = message[1:].strip()
            
            with get_session() as session:
                products = get_product_by_name(session, query_name)
                
                if products:
                    resp = "\n\n".join([
                        f"نام: {p.title}\n"
                        f"قیمت: {p.price} تومان\n"
                        f"فروشنده: {p.seller}\n"
                        f"گارانتی: {p.warranty}"
                        for p in products
                        ])
                    await self.send_message_bot(chat_id, f"کالاهای ذخیره شده برای {query_name}:\n{resp}", message_id)
                    
                else:
                    await self.send_message_bot(chat_id, "چنین کالایی در دیتابیس یافت نشد.", message_id)
                    
            return
        
        await self.send_message_bot(chat_id, message, message_id if message_id else 0)