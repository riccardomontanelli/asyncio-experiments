import asyncio
import time

def sync_function(test_param: str) -> str:
    print("Synchronous function")

    time.sleep(0.1)

    return f"Sync Result: {test_param}"

async def async_function(test_param: str) -> str:
    print("This is an asynchronous function")
    await asyncio.sleep(0.1)

    return f"Aysnc Result: {test_param}"

async def main():
    # loop = asyncio.get_running_loop()
    # future = loop.create_future()
    # print(f"Empty Future: {future}")

    # future.set_result("Future Result: Test")
    # future_result = await future
    # print(future_result)

    # coroutine_obj = async_function("Test")
    # print(coroutine_obj)

    # coroutine_result = await coroutine_obj
    # print(coroutine_result)

    task = asyncio.create_task(async_function("Test"))
    print(task)

    task_result = await task
    print(task_result)

if __name__ == "__main__":
    asyncio.run(main())