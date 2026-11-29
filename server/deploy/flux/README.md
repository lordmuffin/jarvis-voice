# Flux objects for jarvis-live

This repo's side of a Flux tenant (np-home-homelab `docs/flux-tenants.md`, the contract).
The platform keeps one stub per channel per cluster; everything below the stub is here.

```
np-home-homelab                                    this repo
clusters/k3s2/tenants/jarvis-live.yaml       ──▶  server/deploy/flux/k3s2/live/
  Namespace jarvis-live                              jarvis-live.yaml   Flux Kustomization → ../../../k8s/jarvis-live
  ServiceAccount flux-tenant (admin, own ns)         ../../../k8s/tenant/live   PodMonitor, dashboard
  GitRepository flux-tenant  (deploy/live)
  Kustomization flux-tenant  (this directory)
  default-deny egress + DNS
clusters/k3s2/tenants/jarvis-live-lab.yaml   ──▶  server/deploy/flux/k3s2/lab/
  … the same, branch deploy/lab                      jarvis-live-lab.yaml  → ../../../k8s/jarvis-live-lab
                                                     ../../../k8s/tenant/lab    PodMonitor, LAN ingest Service
```

The stubs don't exist yet. Until np-home-homelab swaps to them (its Stage 8), its own
`ai-jarvis-live` and `ai-jarvis-live-lab` keep applying the channel overlays, and nothing in
this directory runs. [`../PLATFORM-HANDOFF.md`](../PLATFORM-HANDOFF.md) is what the swap
needs to know.

## Rules (the tenant guardrails)

The platform's admission policy enforces the Flux ones in the cluster; `flux-tenant-lint`
in *Deploy CI* and `scripts/tdd/test_flux_tenant.py` (`make test-policy`) enforce all of them
here.

- Every Flux Kustomization sets `serviceAccountName: flux-tenant` and reads
  `GitRepository/flux-tenant`, the platform's source. This repo creates no sources.
- No namespace on a Flux object here, and no `dependsOn`, `sourceRef` or `targetNamespace`
  naming another namespace. The entry's `targetNamespace` places everything.
- `timeout` at most `5m`. `wait: true` only on a Kustomization that another one here
  `dependsOn`, annotated `homelab.apj.dev/dependson-target: "true"`. Neither channel waits.
- No cluster-scoped objects, Namespace included: the stub owns it.
- No environment-private values: this repo is public. They come from 1Password items.

## Running the lint locally

```bash
export HOMELAB_GITOPS_DIR=~/git/homelab-gitops   # a checkout at the SHA deploy-ci pins
make test-policy                                  # also runs the lint when that is set
# or directly, from that checkout:
python3 -m scripts.flux_tenant_lint --cluster k3s2 --root <this repo> --paths server/deploy/flux/k3s2
```
