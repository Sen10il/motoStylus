#!/bin/bash
# Build one part: build.sh <stylus|core|holder|adapter|all|path|tip_test|ring_test> <name> [NAME=EXPR ...]. Leaves <name>.sc in /var/lib/motostylus-sc and prints the checks.
cd "$(dirname "$0")" && python3 ${GEN:-gen_stylus.py} "$1" "/tmp/$2.json" "${@:3}" || exit 1
./sc.sh run - --results --quiet --save "$2.sc" < "/tmp/$2.json" > "/tmp/$2.out" 2> "/tmp/$2.err"; rc=$?
[ $rc = 75 ] && { cat "/tmp/$2.err"; exit 75; }
python3 - "$2" $rc <<'PY'
import re,sys
n,rc=sys.argv[1:]; t=open(f'/tmp/{n}.out').read(); e=open(f'/tmp/{n}.err').read()
print('exit',rc,'| sketch dof',re.findall(r'"dof": (\d+),\s+"failing"',t),'| warnings',re.findall(r'"warning": "([^"]*)"',t)); 
if rc!='0': print((re.findall(r'"error": .*',t) or [''])[-1][:900]); print(e[-1200:])
PY
exit $rc
