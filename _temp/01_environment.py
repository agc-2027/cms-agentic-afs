"""Where am I: user, host, image, hub. Values of secret-looking variables are never printed."""

import getpass
import os
import platform
import sys

SECRET_WORDS = ("TOKEN", "SECRET", "KEY", "PASSWORD", "PASSWD", "CREDENTIAL")
INTERESTING = ("JUPYTER", "DASK", "CONDOR", "SERVICEX", "MCP", "RUCIO", "X509", "COFFEA", "IMAGE")

print("user:", getpass.getuser())
print("host:", platform.node())
print("python:", sys.version.split()[0], sys.executable)
print("home:", os.path.expanduser("~"))
for name in sorted(os.environ):
    if any(word in name.upper() for word in INTERESTING):
        secret = any(word in name.upper() for word in SECRET_WORDS)
        print(f"env {name} =", "<set, hidden>" if secret else os.environ[name])
