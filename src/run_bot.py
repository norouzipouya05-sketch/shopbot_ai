from src.core.bot.update_bot import UpdateBot
import asyncio
import uvicorn

async def start_bot():
    update = UpdateBot()
    while True:
        await update.poll_updates_bot()
        await asyncio.sleep(0.2)

async def start_api():
    config = uvicorn.Config(
        "src.api_main:app",
        host="127.0.0.1",
        port=8000,
        reload=False
    )
    server = uvicorn.Server(config)
    await server.serve()

async def main():
    await asyncio.gather(
        start_api(),
        start_bot()
    )

if __name__ == "__main__":
    asyncio.run(main())
