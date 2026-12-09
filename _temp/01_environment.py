"""Where am I: user, host, image, hub.

Values of secret-looking variables are never printed. Kubernetes service variables are left out:
there is one group per service in the namespace, and they carry the names of other users.
"""

import getpass
import os
import platform
import sys

SECRET_WORDS = ("TOKEN", "SECRET", "KEY", "PASSWORD", "PASSWD", "CREDENTIAL")
INTERESTING = ("JUPYTER", "DASK", "CONDOR", "SERVICEX", "MCP", "RUCIO", "X509", "COFFEA", "IMAGE")
KUBERNETES_SERVICE_PARTS = ("_SERVICE_HOST", "_SERVICE_PORT", "_PORT")

print("user:", getpass.getuser())
print("host:", platform.node())
print("python:", sys.version.split()[0], sys.executable)
print("home:", os.path.expanduser("~"))
service_variables = [name for name in os.environ if any(part in name for part in KUBERNETES_SERVICE_PARTS)]
print("kubernetes service variables left out:", len(service_variables))
for name in sorted(os.environ):
    if name in service_variables:
        continue
    if any(word in name.upper() for word in INTERESTING):
        secret = any(word in name.upper() for word in SECRET_WORDS)
        print(f"env {name} =", "<set, hidden>" if secret else os.environ[name])
