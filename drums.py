import asyncio
import websockets
import json
import threading
from pybooklid import LidSensor

clients = set()
current_angle = 90.0

def sensor_thread():
    global current_angle
    with LidSensor() as sensor:
        try:
            for angle in sensor.monitor(interval=0.05):
                current_angle = angle
        except Exception as e:
            print("Sensor error:", e)

async def handler(websocket):
    clients.add(websocket)
    print(f"\nDrumset Client connected! Total clients: {len(clients)}")
    try:
        await websocket.wait_closed()
    finally:
        clients.remove(websocket)
        print(f"\nDrumset Client disconnected. Total clients: {len(clients)}")

async def broadcast_angle():
    last_angle = None
    while True:
        if clients and current_angle != last_angle:
            last_angle = current_angle
            print(f"\rCurrent Lid Angle: {current_angle:.2f}°   ", end="", flush=True)
            message = json.dumps({"angle": current_angle})
            for client in list(clients):
                try:
                    await client.send(message)
                except websockets.ConnectionClosed:
                    pass
        await asyncio.sleep(0.05)

async def main():
    t = threading.Thread(target=sensor_thread, daemon=True)
    t.start()
    
    async with websockets.serve(handler, "localhost", 8766):
        print("Drumset Bridge active! Waiting for your web app on port 8766...")
        await broadcast_angle()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nStopping Drumset Bridge...")
