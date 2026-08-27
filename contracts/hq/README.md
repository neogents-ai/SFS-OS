# HQ Contract Package

Status: **planned integration contracts; no runtime implementation**

This package defines the version 1 SoulFood Sushi HQ payloads with JSON Schema Draft 2020-12. Canonical schema IDs use:

`https://schemas.neogents.ai/sfs-os/hq/v1/<name>.schema.json`

The URL is a stable identifier, not a requirement to fetch schemas over the network. Validators should preload every file in `schemas/` into a local registry and resolve absolute `$ref` values by `$id`.

Files in `examples/` are synthetic and contain no real learner data. Each `<name>.example.json` validates against `schemas/<name>.schema.json`. The HQ snapshot exercises the exact six-gate order; the validated inline enum examples exercise every `GateId` and `GateStatus` value.

Breaking changes require a new major ID path such as `/v2/`. Additive changes must account for the schemas' strict `additionalProperties: false` behavior.

These contracts cannot enforce curriculum policy or cross-request authorization by themselves. The Python SFS backend remains the sole authority for gate transitions, XP, rank, and eligibility.
