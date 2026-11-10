# Threads: start() and join()

`t.start()` kicks a thread off running in the background -- the main thread
doesn't wait for it, it just moves on to the next line immediately.

`t.join()` is what makes the main thread wait: it blocks until that
specific thread finishes. Without `join()`, code after `start()` (like a
final `print`) can run before the threads are actually done.

![Main thread starting t1 and t2, each joining back before print("bye")](images/thread_join_flow.png)

So the flow in the diagram is:

1. Main thread starts `t1` (hello) and `t2` (hi) -- both now run concurrently.
2. Main thread calls `join()` on each one, and blocks until both finish.
3. Only once both threads have rejoined does `print("bye")` run.

`basic_understanding.py` currently starts `t1` and `t2` but doesn't `join()`
them -- worth adding, so the "bye" print (if added) waits for both threads
instead of racing them.
