"""Does the session's HTCondor Dask cluster run work?

coffea-casa starts one cluster with JupyterLab, "Coffea Casa Adaptive Cluster", with its
scheduler at tls://localhost:8786 and adaptive scaling between 1 and 50 workers
(docker/dask/labextension.yaml in the coffea-casa repository).
If that scheduler answers, this script uses it as it is. If it does not, the script starts
a cluster the documented way with the same limits, and closes it at the end.
Sends 200 tiny tasks and waits at most 5 minutes for them.
"""

import socket
import subprocess
import time

from dask.distributed import Client, wait

MIN_WORKERS = 1
MAX_WORKERS = 50
WAIT_SECONDS = 300


def scheduler_on_localhost() -> bool:
    try:
        socket.create_connection(("localhost", 8786), timeout=3).close()
    except OSError:
        return False
    return True


cluster = None
if scheduler_on_localhost():
    print("scheduler at tls://localhost:8786: answers, using the cluster JupyterLab started")
    client = Client("tls://localhost:8786", timeout=30)
else:
    print("scheduler at tls://localhost:8786: no answer, starting a CoffeaCasaCluster")
    from coffea_casa import CoffeaCasaCluster

    cluster = CoffeaCasaCluster()
    cluster.adapt(minimum=MIN_WORKERS, maximum=MAX_WORKERS)
    client = Client(cluster)

print("client:", client)
print("workers before any work:", len(client.scheduler_info()["workers"]))
start = time.time()
futures = client.map(lambda x: x + 1, range(200))
try:
    wait(futures, timeout=WAIT_SECONDS)
    total = sum(client.gather(futures))
    print(f"200 tasks done in {time.time() - start:.0f} seconds, sum = {total} (expected 20100)")
except Exception as error:
    print(f"tasks not done after {time.time() - start:.0f} seconds: {type(error).__name__}: {error}")
    client.cancel(futures)
    print("batch queue of this session, where the Dask workers run as jobs:")
    print(subprocess.run(["condor_q", "-nobatch"], capture_output=True, text=True).stdout[-3000:])
print("workers after the work:", len(client.scheduler_info()["workers"]))
if cluster is not None:
    client.close()
    cluster.close()
    print("closed the cluster this script started")
