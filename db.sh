#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
bin=node_modules/@embedded-postgres/linux-x64/native/bin
export PGDATA="$PWD/.pgdata"
if [[ ${1:-start} == stop ]]; then
  exec "$bin/pg_ctl" stop -m fast
fi
if [[ ! -f "$PGDATA/PG_VERSION" ]]; then
  "$bin/initdb" -U taxbridge --auth-local=trust --auth-host=reject --locale=C -E UTF8
fi
if ! "$bin/pg_ctl" status >/dev/null; then
  "$bin/pg_ctl" -l "$PGDATA/server.log" -o "-h 127.0.0.1 -p 5432 -k '$PGDATA'" -w start
fi
