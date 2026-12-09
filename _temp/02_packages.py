"""Versions of the packages the sprints need, and anything MCP-related that is installed."""

import importlib
import subprocess

PACKAGES = [
    "uproot", "awkward", "hist", "matplotlib", "numpy", "XRootD", "fsspec_xrootd",
    "coffea", "dask", "distributed", "correctionlib", "cabinetry", "pyhf", "servicex", "xgboost",
    "jupyter_mcp_server", "jupyter_mcp_tools", "htcondor",
]
for name in PACKAGES:
    try:
        module = importlib.import_module(name)
        print(f"{name}: {getattr(module, '__version__', 'installed, no __version__')}")
    except Exception as error:
        print(f"{name}: NOT IMPORTABLE ({type(error).__name__}: {error})")

for command in (
    "pip list 2>/dev/null | grep -i -E 'mcp|rucio|servicex|histserv' || echo 'pip: nothing matching mcp, rucio, servicex, histserv'",
    "jupyter server extension list 2>&1 | grep -i -E 'mcp|enabled' | head -n 30",
    "jupyter labextension list 2>&1 | grep -i mcp || echo 'labextensions: nothing matching mcp'",
):
    print(f"\n$ {command}")
    print(subprocess.run(command, shell=True, capture_output=True, text=True).stdout.strip())
