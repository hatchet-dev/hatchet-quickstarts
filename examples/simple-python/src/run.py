import asyncio

from workflows.first_workflow import SimpleInput, my_task


async def main() -> None:
    result = await my_task.aio_run(SimpleInput(message="Hello, world!"))

    print(
        "Finished running task, and got the meaning of life! The meaning of life is:",
        result["meaning_of_life"],
    )


if __name__ == "__main__":
    asyncio.run(main())
