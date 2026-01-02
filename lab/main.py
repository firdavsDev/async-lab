import asyncio

# from cases.bench_uvloop import main
# from cases.bench_trio import main
# from cases.bench_asyncio import main
# from cases.queue_backpressure import main
# from cases.semaphore_fix import main
# from cases.task_explosion import main
# from cases.no_backpressure import main
# from cases.blocking_sleep import main
from cases.cpu_hashlib import main

if __name__ == "__main__":
    asyncio.run(main())
