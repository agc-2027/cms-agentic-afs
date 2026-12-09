#!/bin/bash
# Which command-line tools and credentials the session has. Only presence is reported, never contents.
for tool in git condor_submit condor_q condor_status rucio xrdfs voms-proxy-info servicex claude; do
    path=$(command -v "$tool" 2>/dev/null) && echo "$tool: $path" || echo "$tool: NOT FOUND"
done
for file in ~/.servicex servicex.yaml ~/servicex.yaml ~/.rucio/rucio.cfg /etc/rucio/rucio.cfg "/tmp/x509up_u$(id -u)"; do
    [ -e "$file" ] && echo "$file: present" || echo "$file: absent"
done
condor_version 2>&1 | head -n 2
condor_status -total 2>&1 | tail -n 6
