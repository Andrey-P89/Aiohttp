import aiohttp
import asyncio

async def main():
    async with aiohttp.ClientSession() as session:
        async with session.post('http://localhost:8080/ads',
                                json={"title": "First", "description": "first desc", "owner_id": 2}
                                ) as resp:
            print(resp.status)
            print(await resp.text())

async def main():
    async with aiohttp.ClientSession() as session:
        async with session.get('http://localhost:8080/ads/1') as resp:
            print(resp.status)
            print(await resp.text())

async def main():
    async with aiohttp.ClientSession() as session:
        async with session.patch('http://localhost:8080/ads/1',
            json={"title": "First patch", "description": "first desc patch", "owner_id": 21}
        ) as resp:
            print(resp.status)
            print(await resp.text())


async def main():
    async with aiohttp.ClientSession() as session:
        async with session.delete('http://localhost:8080/ads/1') as resp:
            print(resp.status)
            print(await resp.text())

asyncio.run(main())