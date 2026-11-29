#!/usr/bin/env bash
# Wait until the job's `postgres` service accepts TCP connections. Usage: wait-for-postgres.sh [HOST] [PORT]
#
# On Forgejo the job container has no Docker socket (homelab-gitops docs/forgejo.md,
# Docker-in-Docker), so the tests can't start a testcontainer. The workflow runs Postgres as
# a `services:` container instead and points JARVIS_LIVE_TEST_DATABASE_URL at it. The runner
# may hand over the job before Postgres listens, so wait here rather than fail in a fixture.
set -euo pipefail

host=${1:-postgres}
port=${2:-5432}

for _ in $(seq 1 90); do
  if (exec 3<>"/dev/tcp/$host/$port") 2>/dev/null; then
    echo "postgres is up at $host:$port"
    exit 0
  fi
  sleep 1
done
echo "::error::postgres did not come up at $host:$port within 90 s" >&2
exit 1
