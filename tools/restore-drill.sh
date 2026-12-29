#!/bin/sh
# 仅处理临时生成的虚构记录。容器无网络、无宿主挂载，退出时清理。
set -eu
image='restic/restic:0.18.1@sha256:39d9072fb5651c80d75c7a811612eb60b4c06b32ffe87c2e9f3c7222e1797e76'
docker run --rm -i --network none --read-only --cap-drop ALL --security-opt no-new-privileges --user 1000:1000 --tmpfs /tmp:rw,noexec,nosuid,size=256m,mode=1777 --entrypoint /bin/sh "$image" -s <<'LAB'
set -eu
umask 077
cd /tmp
export RESTIC_REPOSITORY=/tmp/repository RESTIC_PASSWORD_FILE=/tmp/lab-password RESTIC_CACHE_DIR=/tmp/cache
head -c 32 /dev/urandom | base64 > "$RESTIC_PASSWORD_FILE"
mkdir orders
printf 'order,total\nA001,41\nA002,59\n' > orders/demo.csv
sha256sum orders/demo.csv > /tmp/baseline
restic version
restic init
restic backup /tmp/orders
restic check --read-data
restic restore latest --target /tmp/recovered
cd /tmp/recovered/tmp
sha256sum -c /tmp/baseline
awk -F, 'NR>1 {s+=$2} END {if (NR!=3 || s!=100) exit 1; print "PASS: restored 2 orders, total 100"}' orders/demo.csv
LAB
