import asyncio
import time

"""We can create a group of task to run the together"""


async def fetch_data(param):
    await asyncio.sleep(param)
    return f"Result of {param}"

async def main():
    task1 = asyncio.create_task(fetch_data(1))
    task2 = asyncio.create_task(fetch_data(2))
    result1 = await task1
    result2 = await task2
    print(f"Task 1 and 2 awaited results : {[result1, result2]}")

    # Gather coroutines
    """Gather coroutines is used if we don't need to knwo what's happening in the tasks.
    return_exceptions is default False, will handle the exception, if a task fails the other tasks
    will run. The reuslts is the list of results or exception
    """
    coroutines = [fetch_data(i) for i in range(1,3)]
    results = await asyncio.gather(*coroutines, return_exceptions=True) # scheduled and runned at the same time
    print(f"Coroutines Results: {results}")

    # Gather tasks
    """Gather tasks is useful since we have so tasks object and we can know about what's happening.
    With tasks in case of exception.
    """
    tasks = [asyncio.create_task(fetch_data(i)) for i in range(1,3)] # create a task schedule it but not run like coroutines
    results = await asyncio.gather(*tasks)
    print(f"Task Results: {results}")

    # Task group
    """With the context manager. We're not awaiting anything, it is automated
    It's useful for setting up or tering down connections.
    In this case if 1 task fails the whole group will fail. We want all tasks to run succesfully
    """
    async with asyncio.TaskGroup() as tg:
        results = [tg.create_task(fetch_data(i)) for i in range(1,3)]
        # All tasks are awaited when the context manager exits
    print(f"Task Group Results: {[result.result() for result in results]}")

    return "Main Coroutine Done"

t1 = time.perf_counter()

results = asyncio.run(main())
print(results)

t2 = time.perf_counter()

print(f"Results in {t2 - t1:.2f} seconds")
