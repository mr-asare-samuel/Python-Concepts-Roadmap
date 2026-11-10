# Comparing concurrency models on two kinds of work: tasks that WAIT
# (I/O-bound, e.g. a network call) vs. tasks that CALCULATE (CPU-bound).
# Threads and asyncio both help with waiting because the GIL is released
# while a thread sleeps or an await is pending. Threads do NOT help with
# calculating because the GIL lets only one thread run Python bytecode at
# a time -- only separate processes can use multiple CPU cores for that.

import asyncio
import time
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor


# ---------- waiting work (I/O-bound) ----------

# plain blocking version: each call fully occupies the caller for 0.5s (500 milliseconds)
def wait_task(n):
    time.sleep(0.5)          # pretend this is a network call
    return n


# async version: await hands control back to the event loop while waiting,
# so other coroutines can run during that 0.5s instead of the call blocking
async def async_wait_task(n):
    await asyncio.sleep(0.5)  # the async version of waiting
    return n


# runs `count` async_wait_task coroutines concurrently and waits for all of them
async def run_async(count):
    return await asyncio.gather(*(async_wait_task(i) for i in range(count)))


# ---------- calculating work (CPU-bound) ----------

# a tight loop that keeps the CPU busy -- no waiting, so threads can't overlap it
def cpu_task(n):
    total = 0
    for i in range(3_000_000):
        total += i * i
    return total


# helper: run func(), print how long it took labeled with `label`
def timed(label, func):
    start = time.perf_counter()
    func()
    print(f"{label:<28} {time.perf_counter() - start:.2f}s")


if __name__ == "__main__":
    print("--- 5 tasks that WAIT 0.5s each ---")
    # sequential: 5 x 0.5s back to back -- ~2.5s total
    timed("one after another", lambda: [wait_task(i) for i in range(5)])
    # threads: all 5 sleep concurrently -- ~0.5s total, since sleeping releases the GIL
    timed("threads", lambda: list(ThreadPoolExecutor(5).map(wait_task, range(5))))
    # asyncio: same idea as threads, but single-threaded coroutines instead of OS threads
    timed("asyncio", lambda: asyncio.run(run_async(5)))
    # asyncio scales to many more concurrent waiters than threads reasonably would
    timed("asyncio, 1000 tasks", lambda: asyncio.run(run_async(1000)))

    print("\n--- 4 tasks that CALCULATE ---")
    # sequential: 4 tasks run one after another, no overlap
    timed("one after another", lambda: [cpu_task(i) for i in range(4)])
    # threads: barely faster than sequential -- the GIL serializes the CPU work anyway
    timed("threads", lambda: list(ThreadPoolExecutor(4).map(cpu_task, range(4))))
    # processes: each gets its own interpreter and GIL, so they run on separate cores in parallel
    timed("processes", lambda: list(ProcessPoolExecutor(4).map(cpu_task, range(4))))