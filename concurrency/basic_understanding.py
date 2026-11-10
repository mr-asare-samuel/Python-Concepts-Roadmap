# Task: a unit of work to get done -- e.g. "download this file" or
# "calculate this sum". A task doesn't care how it gets run; thread,
# process, or plain sequential code are all just different ways to run one.
#
# Thread: a separate line of execution inside the SAME process, sharing
# that process's memory. Cheap to create and switch between, and great for
# tasks that spend most of their time WAITING (network calls, file I/O,
# sleep) because one thread can run while another is blocked waiting.
#
# GIL (Global Interpreter Lock): CPython's lock that allows only one thread
# to execute Python bytecode at a time, even on a multi-core machine. It's
# released while a thread is waiting (I/O, sleep) -- which is why threads
# speed up I/O-bound tasks -- but NOT while a thread is doing CPU work, so
# threads can't make pure computation run on multiple cores at once.
#
# Multiprocessing: runs tasks in separate OS PROCESSES instead of threads.
# Each process gets its own Python interpreter and its own GIL, so they
# really can run on different CPU cores at the same time. Heavier to start
# than a thread (separate memory, no automatic sharing) but the only way to
# get true parallelism for CPU-bound work in Python.
#
# Why we need both: threads for tasks that mostly WAIT (I/O-bound) -- cheap
# concurrency without needing multiple cores. Processes for tasks that
# mostly CALCULATE (CPU-bound) -- the GIL blocks threads from helping there,
# so only separate processes can use more than one core.

from time import sleep, time
from threading import Thread
from multiprocessing import Process

"""____Class Style____ """

# Without Thread; How your code workd from top to down

class Hello:
    def do(self):
        for i in range(5):
            print("Hello", i+1)


class Hi:
    def do(self):
        for i in range(5):
            print("Hi", i+1)

"""
Output: From top to down, one finishes and the other starts

Hello 1
Hello 2
Hello 3
Hello 4
Hello 5
Hi 1
Hi 2
Hi 3
Hi 4
Hi 5

"""


# With Threads

class Hello_new(Thread):
    def run(self):
        for i in range(5):
            print("Hello", i+1)


class Hi_new(Thread):
    def run(self):
        for i in range(5):
            print("Hi", i+1)


""" ___Function Style___"""


def hello():
    for i in range(5):
        print("Hello", i+1)
        sleep(0.01)    # yield control so the scheduler can switch threads


def hi():
    for i in range(5):
        print("Hi", i+1)
        sleep(0.01)    # yield control so the scheduler can switch threads



def downloads(file_name):
    print("Downloading file...", file_name)
    sleep(0.5)
    print("Download Complete")



def calculate(n1, n2):
    sum = 0
    for n in range(n1, n2):
        sum += n*n










if __name__ == "__main__":

    # Scenario: plain classes vs Thread subclasses -- calling .do() runs
    # each one to completion before the next starts; .start() on the
    # Thread subclasses would run them concurrently instead

    """

    t1 = Hello()
    t2 = Hi()

    t1.do()
    t2.do()

    print("  ")
# With Threads

    t3 = Hello_new()
    t4 = Hi_new()

    t3.start()
    t4.start()

    """

    # Scenario: function-based threads with join() -- start() launches both
    # concurrently, then join() makes the main thread wait for each one to
    # finish before "Bye" prints, so the output isn't cut off mid-run

    """

    t1 = Thread(target = hello)
    t2 = Thread(target = hi)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Bye")

    """

    # Scenario: downloading 3 files one at a time (I/O-bound, sequential) --
    # total time is roughly the sum of each individual download

    """
    files = ['video.mp4', 'image.png', 'data.csv']

    # Without Thread ....

    start = time()

    for f in files:
        downloads(f)

    end = time()

    print(f"Download took: {end - start:.2f} seconds" )

    """

    # Scenario: same 3 downloads, but each on its own thread -- since
    # downloading is I/O-bound (mostly waiting), the threads overlap and
    # total time is close to the length of the single slowest download

    """
    # With Thread

    threads = []

    start = time()

    for f in files:
        t = Thread(target=downloads, args=(f,))
        threads.append(t)

    for t in threads:
        t.start()

    for t in threads:
        t.join()
        
    
    end = time()

    print(f"Download took: {end - start:.2f} seconds" )

    """

    # Scenario: CPU-bound work (calculate) compared three ways -- serial,
    # threads, and processes -- to see which ones actually speed it up

    num = 50_000_000

    # baseline: one call doing the whole range, nothing concurrent
    start = time()

    calculate(0, num)

    end = time()

    print(f"serial time: {end - start:.2f} seconds" )


    mid = num // 2

    # threads splitting the range in half -- expect little to no speedup,
    # since the GIL serializes CPU-bound bytecode across threads
    t1 = Thread(target=calculate, args = (0, mid))
    t2 = Thread(target=calculate, args = (mid, num))


    start = time()

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    end = time()

    print(f"parallel with threads time: {end - start:.2f} seconds" )

    # processes splitting the same range -- each gets its own interpreter
    # and GIL, so this is the one that actually runs on separate cores
    t1 = Process(target=calculate, args = (0, mid))
    t2 = Process(target=calculate, args = (mid, num))


    start = time()

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    end = time()

    print(f"parallel with process time: {end - start:.2f} seconds" )

    print("Bye")
