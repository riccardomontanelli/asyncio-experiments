import asyncio
import time

# Not correct way to run a asynchronous code, since we wait for each task completeion before going on the next

async def fetch_data(param):
    print(f"DO something with {param}....")
    await asyncio.sleep(param)
    print(f"Done with {param}")
    return f"Result of {param}"

async def main():
    task1 = fetch_data(1) # Could be awaited directly
    task2 = fetch_data(2)
    result1 = await task1
    print("Task 1 fully completed")
    result2 = await task2
    print("Task 2 fully completed")
    return [result1, result2]

t1 = time.perf_counter()

result = asyncio.run(main())
print(result)

t2 = time.perf_counter()
print(f"Finished in {t2 - t1:.2f} seconds")