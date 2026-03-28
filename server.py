import asyncio
import websockets
import json
import os




clients = {}

async def handler(websocket):
    room = None
    try:
        async for message in websocket:
            data = json.loads(message)

            if data["type"] == "join":
                room = data["room"]
                if room not in clients:
                    clients[room] = []
                clients[room].append(websocket)

            else:
                if room in clients:
                    for client in clients[room]:
                        if client != websocket:
                            await client.send(message)

    except Exception as e:
         print("ERROR:", e)
    
    finally:
        if room and websocket in clients.get(room, []):
            clients[room].remove(websocket)


async def main():
    port = int(os.environ.get("PORT", 8765))
    async with websockets.serve(handler, "0.0.0.0", port):
        print(" server running on ",port)
        await asyncio.Future()  # run forever


asyncio.run(main())