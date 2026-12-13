#!/bin/sh
set -eu

while :; do
    date '+%H:%M:%S'
    vm_stat | grep -E 'page size|Pages stored in compressor|Pages occupied by compressor'
    sysctl vm.swapusage
    sleep 1
done