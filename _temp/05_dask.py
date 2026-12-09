"""Does the session's Dask scheduler answer, and do workers come when there is work?

Sends 200 tiny tasks and does not ask for workers itself.
"""

import time

from dask.distributed import Client

client = Client("tls://localhost:8786", timeout=30)
print("client:", client)
print("workers before any work:", len(client.scheduler_info()["workers"]))
start = time.time()
futures = client.map(lambda x: x + 1, range(200))
try:
    total = sum(client.gather(futures))
    print(f"200 tasks done in {time.time() - start:.0f} seconds, sum = {total} (expected 20100)")
except Exception as error:
    print(f"tasks failed after {time.time() - start:.0f} seconds: {type(error).__name__}: {error}")
print("workers after the work:", len(client.scheduler_info()["workers"]))
