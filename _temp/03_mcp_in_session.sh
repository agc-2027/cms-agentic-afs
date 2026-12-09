#!/bin/bash
# Is an MCP endpoint served by the Jupyter server of this session? No token is sent,
# so 401 or 403 means "something is there", 404 means "nothing is there".
prefix="${JUPYTERHUB_SERVICE_PREFIX:-/}"
port="${JUPYTER_PORT:-8888}"
for path in mcp mcp/healthz api/status; do
    code=$(curl -s -o /dev/null --max-time 10 -w "%{http_code}" "http://127.0.0.1:${port}${prefix}${path}")
    echo "GET http://127.0.0.1:${port}${prefix}${path} -> HTTP ${code}"
done
echo "processes with mcp in the name:"
pgrep -af mcp || echo "none"
