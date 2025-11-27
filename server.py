import os
import asyncio
import websockets

PORT=int(os.getenv("PORT",8080))

async def handler(ws,path):
    print("Client connected")
    try:
        async for msg in ws:
            print("Got:",msg)
            await ws.send(msg)
    except:
        pass
    print("Client disconnected")

async def main():
    async with websockets.serve(handler,"0.0.0.0",PORT):
        print("Tunnel running on port",PORT)
        await asyncio.Future()

asyncio.run(main())
