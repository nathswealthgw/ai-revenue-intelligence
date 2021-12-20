import asyncio
import time

import httpx

URL = 'http://localhost:8000/healthz'


async def hit(client: httpx.AsyncClient) -> int:
    r = await client.get(URL)
    return r.status_code


async def main(total: int = 500):
    start = time.time()
    async with httpx.AsyncClient(timeout=5) as client:
        responses = await asyncio.gather(*[hit(client) for _ in range(total)])
    elapsed = time.time() - start
    print({
        'requests': total,
        'elapsed_s': round(elapsed, 2),
        'rps': round(total / elapsed, 2),
        'success_rate': round(sum(1 for c in responses if c == 200) / total, 3),
    })


if __name__ == '__main__':
    asyncio.run(main())
