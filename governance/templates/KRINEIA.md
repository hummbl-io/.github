# KRINEIA.md — <repo>

> **This is a starter template from `hummbl-io/.github/governance/templates/`. Do not copy verbatim. Replace every `<repo>`, `<...>` placeholder, and `REPO-SPECIFIC:` marker with locally specific content. Delete this banner.**
>
> Canonical standard: `hummbl-io/hummbl-governance/docs/standards/HUMMBL_REPO_STANDARD.md` (internal repo — fleet members only)
> Canonical receipt schema: `hummbl-io/krineia/RECEIPT_SCHEMA.md` (internal repo — fleet members only)
>
> This file is a **repo-local governance manifest**. It does **not** redefine the receipt schema. Repo-specific data belongs inside receipt `state`, never as new top-level envelope fields. The v0.1 envelope has exactly six top-level fields: `id`, `time`, `state`, `drift`, `prev_hash`, `hash`.

---
krineia_manifest_version: "0.1"
schema: "krineia-manifest@0.1"

repo:
  full_name: "hummbl-io/<repo>"
  default_branch: "main"
  visibility: "<public|private>"

authority:
  steward: "<steward>"
  approving_human: "Reuben Bowlby"
  source_of_record: "git"
  receipt_authority: "external_observer"

governance_profile:
  status: "adopted"
  krineia_required: true
  trust_root_mode: "deployment_asserted"
  receipt_chain_required_for:
    - "canonical_docs"
    - "schema_changes"
    - "agent_handoffs"
    - "authority_changes"
    - "release_tags"

chains:
  primary:
    chain_id: "<repo>-primary"
    storage: "_receipts/krineia/primary.jsonl"
    genesis_policy: "repo_bootstrap"
    hash_algorithm: "sha256"
    canonicalization: "json.dumps(sort_keys=True,separators=(',',':'))"

operators:
  allowed:
    - "append"
    - "project"
    - "cut"
  forbidden:
    - "update"
    - "delete"
    - "rewrite"
    - "summarize_and_replace"
    - "score_and_train"

boundaries:
  no_reward_path_self_reference: true
  external_analysis_only: true
  observed_agent_may_write_receipts: false
  receipts_may_train_agents: false

verification:
  validator: "<REPO-SPECIFIC: e.g. tools/verify_chain.py>"
  required_before_merge: false
  required_before_release: true

related_docs:
  readme: "README.md"
  agents: "AGENTS.md"
  constitution: "CONSTITUTION.md"
  receipt_schema: "hummbl-io/krineia/RECEIPT_SCHEMA.md" (internal repo — fleet members only)

last_reviewed: "YYYY-MM-DD"
---

## Notes

<REPO-SPECIFIC: any repo-local notes about chain bootstrapping, trust-root mode, or deviations from the default profile.>
