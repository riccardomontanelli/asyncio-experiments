import asyncio
import time

async def fetch_data(param):
    print(f"DO something with {param}....")
    await asyncio.sleep(param)
    print(f"Done with {param}")
    return f"Result of {param}"

"""Difference from example2 is that we're not creating the coroutine directly but we're creating the tasks
When we create a task it schedules a coroutine in the vent loop
In the output we can see that do something is printed for both functions without waiting for the function 
to be completed.
Main is scheduled in the event loop
Then the 2 tasks are scheduled
Await stop the actual task in the event loop and go to the next until the task is completed.

When we await something the event loop is going to look for task that are ready and run them
When a task is completed the event loop can find it ready and continue on that
"""

async def main():
    task1 = asyncio.create_task(fetch_data(1))
    task2 = asyncio.create_task(fetch_data(2))
    result = await task1
    print("Task 1 fully completed")
    result2 = await task2
    print("Task 2 completed")
    return [result, result2]

t1 = time.perf_counter()

results = asyncio.run(main())
print(results)

t2 = time.perf_counter()

print(f"Results in {t2 - t1:.2f} seconds")