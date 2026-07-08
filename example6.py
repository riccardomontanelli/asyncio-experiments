import asyncio
import time
from concurrent.futures import ProcessPoolExecutor

# Regular synch function
def fetch_data(param):
    print(f"Do something with {param}", flush=True) # make sure the print is printed in the order they're created
    time.sleep(param)
    print(f"Done with {param}", flush=True)
    return f"Result of {param}"

# We're passing the function to a thread

"""
This will take 4 seconds.
Creating task async and putting in a thread, they're scheduled in the event loop.
The first await will suspend the first coroutine and go to the first task scheduled.
The time.sleep will suspend the task, so the event loop will run the second task in another thread
and the 2 thread will run concurrently. So when the first task is completed the main task will go forward
and await for the task 2. The task 2 will finishes and continue.

Sometimes we don't have an option to do async, in order to do in parallel we need to do in process or thread

"""
async def main():
    """Run in threads. We're wrapping the task in a thread. This makes the task asyncrhonous.
    The task is not runned, there are no (), it's just assigned to a thread
    """
    task1 = asyncio.create_task(asyncio.to_thread(fetch_data, 1))
    task2 = asyncio.create_task(asyncio.to_thread(fetch_data, 2))

    result1 = await task1
    print("Thread 1 fully completed")
    result2 = await task2
    print("Thread 2 fully completed")

    """For process we need to create a loop. Within the process we need to create the tasks passing the 
    exdcutor and the function. This creates two tasks that we can await."""
    loop = asyncio.get_running_loop()

    with ProcessPoolExecutor as executor:
        task1 = loop.run_in_executor(executor, fetch_data, 1)
        task2 = loop.run_in_executor(executor, fetch_data, 2)

        result1 = await task1
        print("Process 1 fully completed")
        result2 = await task2
        print("Process 2 fully completed")

    return [result1, result2]

"""Make sure we don't end up in infinite loop. For multiprocessing example.
When we create multiprocess python run the scirpt in multiple process.
This check avoid to end in infinite loop
"""
if __name__ == "__main__": 
    t1 = time.perf_counter()

    results = asyncio.run(main())
    print(results)

    t2 = time.perf_counter()

    print(f"Results in {t2 - t1:.2f} seconds")





