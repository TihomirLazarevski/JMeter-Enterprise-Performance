#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/.."
profile=${1:-smoke}
case "$profile" in smoke|baseline|load|stress|spike|soak|scalability|recovery) ;; *) exit 2;; esac
run=$(mktemp -d "reports-${profile}-XXXXXX")
jmeter -n -t "test-plans/$profile.jmx" -l "$run/results.jtl" -e -o "$run/html" -j "$run/jmeter.log"
python3 analytics.py "$run/results.jtl"
