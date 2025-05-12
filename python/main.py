import logging
import random
from time import sleep

import anyio
from asapi import Injected, bind, serve
import asyncpg
import logfire
from fastapi import FastAPI
from asyncpg import Pool

app = FastAPI()


@app.get("/fib/{n}")
def fibonacci(n: int) -> int:
    """Compute the Fibonacci number recursively."""
    if random.uniform(0, 1) < 0.1:
        sleep(0.1)
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


@app.get("/divide")
def divide(numerator: int, denominator: int) -> float:
    """Divide two numbers."""
    return numerator / denominator


@app.post("/greet/{name}")
async def greet(name: str, pool: Injected[Pool]) -> str:
    """
    Greet a user by their full name.
    """
    async with pool.acquire() as conn:
        res = await conn.fetchrow(
            "SELECT 'Hello, ' || $1 || '!', pg_sleep(1)",
            name,
        )
        return res[0]


async def main() -> None:
    logfire.configure(
        service_name="python",
        token="<your token>",
        advanced=logfire.AdvancedOptions(
            base_url="https://api-eu.logfire.dev",
        )
    )
    logfire.instrument_fastapi(app)
    logfire.instrument_asyncpg()
    logging.basicConfig(level=logging.INFO, handlers=[logfire.LogfireLoggingHandler()])
    async with asyncpg.pool.create_pool(
        "postgres://postgres:postgres@localhost:5432/postgres"
    ) as pool:
        bind(app, Pool, pool)
        await serve(app, 8000)


if __name__ == "__main__":
    anyio.run(main)
