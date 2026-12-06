import asyncio
from nat.runtime.loader import load_workflow


async def main():
    async with load_workflow("./workflow.yaml") as workflow:
        async with workflow.run("What time is it right now?") as runner:
            result = await runner.result(to_type=str)
            print(f"Final answer: {result}")


if __name__ == "__main__":
    asyncio.run(main())
