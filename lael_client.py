#!/usr/bin/env python3
import asyncio
import websockets
import json

async def chat_with_lael():
    uri = "ws://192.168.1.122:8765"

    try:
        async with websockets.connect(
            uri,
            ping_interval=None,
            ping_timeout=None,
            close_timeout=None,
            max_size=2**26
        ) as websocket:
            print("Connected to Lael AI Server!")
            print("Type 'quit' to exit\n")

            # Receive welcome message
            welcome = await websocket.recv()
            welcome_data = json.loads(welcome)
            print(f"Lael: {welcome_data['message']}")

            while True:
                user_input = input("User: ").strip()

                if user_input.lower() == 'quit':
                    break

                if not user_input:
                    continue

                # Send message
                message = json.dumps({
                    'type': 'chat',
                    'message': user_input
                })
                await websocket.send(message)

                # Get response
                response = await websocket.recv()
                response_data = json.loads(response)
                print(f"Lael: {response_data['message']}")

    except ConnectionRefusedError:
        print("Error: Could not connect to server. Is it running?")
    except websockets.exceptions.ConnectionClosedError as e:
        print(f"Connection closed unexpectedly: {e}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(chat_with_lael())
