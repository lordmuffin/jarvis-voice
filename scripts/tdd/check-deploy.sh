#!/usr/bin/env bash
# GitOps baseline (TDD.md §3b): render both overlays, kubeconform -strict, conftest policies.
set -euo pipefail
cd "$(dirname "$0")/../.."
BIN="$PWD/.tools/bin"
export PATH="$BIN:$PATH"
OUT="$PWD/.tools/render"
POLICY=server/deploy/policy
mkdir -p "$OUT"

# CRD schemas (OnePasswordItem etc.) come from the datree catalog; needs network.
SCHEMAS=(-schema-location default
  -schema-location 'https://raw.githubusercontent.com/datreeio/CRDs-catalog/main/{{.Group}}/{{.ResourceKind}}_{{.ResourceAPIVersion}}.json')

conftest verify -p "$POLICY"

for channel in live lab; do
  dir=server/deploy/k8s/jarvis-live
  [ "$channel" = lab ] && dir=server/deploy/k8s/jarvis-live-lab
  kustomize build "$dir" >"$OUT/$channel.yaml"
  kubeconform -strict -summary "${SCHEMAS[@]}" "$OUT/$channel.yaml"
  conftest test "$OUT/$channel.yaml" -p "$POLICY" --data "$POLICY/exceptions.yaml" -n main -n "$channel"
  conftest test --combine "$OUT/$channel.yaml" -p "$POLICY" -n combined
  # The Flux tenant entry (server/deploy/flux/README.md): the app's Flux Kustomization and
  # the objects absorbed from np-home-homelab.
  kustomize build "server/deploy/flux/k3s2/$channel" >"$OUT/flux-$channel.yaml"
  kubeconform -strict -summary "${SCHEMAS[@]}" "$OUT/flux-$channel.yaml"
done

# Tenant shape and guardrails. Set HOMELAB_GITOPS_DIR to a np-home-homelab checkout to run
# its scripts/flux_tenant_lint too (deploy-ci always does).
python3 -m unittest discover -s scripts/tdd -p "test_*.py"
