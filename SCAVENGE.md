# SCAVENGE.md — hummbl-io org-wide scavenge map

This is the org-wide scavenge index for all `hummbl-io` repos.
A scavenger agent reads this to know where to look for valuable code.

## How to use

1. Find the repo by language or domain below.
2. Check `gh repo view hummbl-io/<name>` for details.
3. Use `gh search repos --owner hummbl-io --topic=<topic>` for topic search.
4. For consolidation targets, see `oss/SCAVENGE.md` for valuable branches.

## Topic taxonomy

| Topic | Meaning |
|-------|---------|
| `hummbl` | Org member |
| `consolidated` | Being merged into oss |
| `scavenge-target` | Has valuable unmerged branches |
| `active-ci` | Has CI enabled |
| `python` `typescript` `shell` `rust` `go` etc. | Primary language |
| `governance` `agents` `research` `security` `cli` `web` `mcp` `personal` `peptide` `publishing` `ai-safety` `data` `infrastructure` `docs-only` | Domain |

## Repos by status

### Consolidation targets (5)

These repos are being merged into `hummbl-io/oss`. See `oss/SCAVENGE.md`
for valuable branch documentation.

| Repo | Language | Description |
|------|----------|-------------|
| `hummbl-agent` | TypeScript | HUMMBL agent - autonomous agent runtime with bus and ledger integratio |
| `hummbl-bibliography` | TeX | HUMMBL Bibliography — provenance corpus, BibTeX citations, and positio |
| `hummbl-doctrine` | Python | HUMMBL doctrine - governance principles and constitutional tier defini |
| `hummbl-governance` | Python | Governance runtime for AI agent orchestration — kill switch, circuit b |
| `hummbl-risk-contracts` | Python |  |

### Active CI (18)

These repos have CI enabled. All use `[self-hosted, Linux]` runners
(except `oss` publish-pypi.yml which uses `ubuntu-latest` for OIDC).

| Repo | Language | Description |
|------|----------|-------------|
| `alchemy-ai-governance-prototype` | TypeScript | AI governance concept prototype for Workday Illuminate deployments (in |
| `apex-nexus` | Python | HUMMBL fleet mesh junction — consolidated fleet surface for all hosts  |
| `arbiter` | Python | Agent-aware code quality scoring — cyclomatic complexity, dependency a |
| `autoresearch-pipeline` | Python | HUMMBL GPU research agent framework for supervised research cycles and |
| `base120` | Python | 120 reasoning operators for structured thinking — stdlib-only, tuple-n |
| `bif` | Python | HUMMBL BIF - Belonging Intelligence Framework for psychological safety |
| `governed-compression` | Python | HUMMBL governed compression - compression with governance-aware artifa |
| `hermes-agent` | Python | The agent that grows with you |
| `hummbl-assurance` | Python |  |
| `hummbl-dashboard` | Python | HUMMBL operational dashboard - fleet health, agent metrics, and observ |
| `hummbl-production` | Python | HUMMBL production - deployment infrastructure and release management |
| `hummbl-research` | Python | research repo |
| `hummbl-tuples` | Python | HUMMBL tuple space - structured relationship tuples for model mappings |
| `mcp-server` | TypeScript | HUMMBL MCP Server |
| `oss` | Python | HUMMBL open-source monorepo — public-publishable packages (Python, JS, |
| `peptide-check-web` | — | Public/consumer-facing peptide-check web surface and frontend |
| `whether-book` | Python | Whether Book — a governed book system that turns external inputs into  |
| `workspace-mcp` | TypeScript |  |

### Actions disabled (169)

CI disabled — no billing impact. Code is still cloneable and scavengable.
These repos don't need CI (internal docs, research, templates, personal).

#### AppleScript (1)

| Repo | Description | Topics |
|------|-------------|--------|
| `bioinformatics-grid-experiment` |  |  |

#### Go (1)

| Repo | Description | Topics |
|------|-------------|--------|
| `hummbl-mesh-ping` |  |  |

#### HTML (5)

| Repo | Description | Topics |
|------|-------------|--------|
| `agents` | Fleet agent governance: skills, rules, audit reports, and skill-regist |  |
| `hummbl-brand` |  |  |
| `hummbl-dev` | HUMMBL, LLC — Governed AI agent infrastructure. Base120 cognitive fram | ai-agents, ai-governance, ai-safety, base120, governance-primitives |
| `hummbl-kernel-forge` |  |  |
| `shared-design-systems` | Shared design systems workspace — canonical tokens, component samples, |  |

#### JavaScript (5)

| Repo | Description | Topics |
|------|-------------|--------|
| `hummbl-asi` | HUMMBL Artificial Super Intelligence Framework |  |
| `hummbl-cyber` | HUMMBL Cyber — Defensive cyber security, Daybreak program, federal/def |  |
| `jsr-app` | JSR (JavaScript Registry) web app — HUMMBL package discovery and docum |  |
| `jsr-extension` | JSR browser extension — HUMMBL package integration for VS Code / JetBr |  |
| `project-audits` |  |  |

#### MDX (1)

| Repo | Description | Topics |
|------|-------------|--------|
| `docs` | Canonical public documentation for HUMMBL AI governance infrastructure | ai-governance, docs, documentation, hummbl, mintlify |

#### PowerShell (3)

| Repo | Description | Topics |
|------|-------------|--------|
| `github-issues` | Local mirror of all GitHub issues/PRs/comments with hourly sync histor |  |
| `hummbl-creative-systems` |  |  |
| `hummbl-legal` | HUMMBL governance overlay — conflict-check, receipt-store, and accepta |  |

#### Python (79)

| Repo | Description | Topics |
|------|-------------|--------|
| `adversary-emulation-playbook` | MITRE ATT&CK adversary emulation with HUMMBL governance audit trails |  |
| `agent-governance-demo-v2` | Runtime safety primitives for AI agent systems — kill switch, circuit  | ai-governance, ai-safety, multi-agent, python, stdlib-only |
| `agent-handoffs` | HUMMBL agent handoffs - structured handoff protocol for agent transiti | ai-agents, ai-governance, handoffs, hummbl, multi-agent |
| `arcana` | Multi-lens governance / political-philosophy analysis pipeline. ARCANA |  |
| `assessment-lab` | HUMMBL assessment laboratory - governance maturity scoring and complia |  |
| `axis` | Axis — governed semantic tuple primitive (candidate). Internal, not ca |  |
| `base120-internal` | Base120 is a deterministic governance substrate for system design, val | ai-agents, ai-governance, ai-safety, base120, governance-primitives |
| `baseN` | HUMMBL BaseN - extended operator catalog beyond Base120 |  |
| `career-ops` |  |  |
| `carnivore-claims` | Provenance-aware claim-evaluation system for carnivore, ketogenic, and | ancestral-health, carnivore, claim-verification, evidence, hummbl |
| `ccl-workbench-private` | Private provenance-aware workbench for Carnivore Claims Ledger source, |  |
| `compendium-as-code` | Governed source-adapter, schemas, provenance, and validation for the C | ai-governance, compendium, hummbl, knowledge-management, python |
| `corpus` |  |  |
| `crab` | CRAB methodology: Check, Reason, Act, Bus for multi-agent coordination | ai-agents, ai-governance, coordination, crab-protocol, hummbl |
| `crab-incubator` | HUMMBL Crab - distributed worktree management for parallel agent execu |  |
| `dirty-runtime-agent` | Read-only workspace and coordination hygiene runtime |  |
| `execution-receipts` | Schemas and examples for evidence-of-execution receipts from agent, wo | audit, governance, provenance, python, receipts |
| `foundermode-app` | Voice-first morning coaching app for founders |  |
| `frontier-lab-readiness` | Governed proof-of-work portfolio for AI research engineering, inferenc |  |
| `general-claim-validator` |  |  |
| `governance-bench` |  |  |
| `governed-agents-agent-governance-demo` | Runtime safety primitives for AI agent systems. Clean public demo. | agent-safety, ai-governance, governance, python, zero-dependency |
| `governed-counterpart` | Generic digital-twin framework with a 15-layer defense stack (R-1 thro |  |
| `household-income-ops` | Private operating repo for ranked household income opportunities, appl |  |
| `huaomp` |  |  |
| `hummbl` | HUMMBL - Human Understanding through Mental Models of Belonging and Le | ai, belonging, framework, governance, mental-models |
| `hummbl-admission-controlled-state` | HUMMBL admission-controlled state - governed state transitions with ad |  |
| `hummbl-axis` | Axis — the ladder that selects which Atlas contradiction to act on. Cl |  |
| `hummbl-brainstorm` | HUMMBL brainstorm - divergent thinking tools powered by Base120 |  |
| `hummbl-bus` |  |  |
| `hummbl-chatgpt-connector` | HUMMBL ChatGPT connector - MCP bridge for Base120 with ChatGPT |  |
| `hummbl-clp` |  |  |
| `hummbl-cognition` |  |  |
| `hummbl-crosswalk-engine` |  |  |
| `hummbl-cyber-workbench` | HUMMBL cyber workbench - security analysis and adversarial testing env |  |
| `hummbl-eval` | HUMMBL evaluation framework - model evaluation suites and benchmark ru |  |
| `hummbl-framework-crosswalks` | HUMMBL framework crosswalks - comparative mappings between Base120 and |  |
| `hummbl-gameboard` | HUMMBL gameboard - gamified reasoning exercises built on Base120 opera |  |
| `hummbl-games` |  |  |
| `hummbl-governance-kernel` | HUMMBL governance kernel - core governance engine with policy enforcem |  |
| `hummbl-graphs` |  |  |
| `hummbl-iac` | Infrastructure-as-Code for the HUMMBL dev fleet — chezmoi dotfiles, pa | ai-governance, chezmoi, devops, dotfiles, hummbl |
| `hummbl-intel-atlas` | HUMMBL Intelligence Atlas - curated intelligence sources and OSINT man |  |
| `hummbl-interaction-control-plane` |  |  |
| `hummbl-kernel-factory` | Meta-kernel factory for generating domain-specific agentic kernels |  |
| `hummbl-lint-config` | Shared ruff lint configuration for the HUMMBL fleet |  |
| `hummbl-media` | HUMMBL media - media generation tools for HUMMBL visual content |  |
| `hummbl-medical` | HUMMBL medical research and experimental tooling | healthcare, medical-governance, peptide, python, regulatory |
| `hummbl-models` | HUMMBL model registry - canonical model definitions and lineage record |  |
| `hummbl-music` | HUMMBL music - musical reasoning models and harmonic analysis operator |  |
| `hummbl-papers` | HUMMBL Research — governance infrastructure papers and reproducibility | academic, ai-governance, hummbl, papers, python |
| `hummbl-profiles` |  |  |
| `hummbl-quality` | HUMMBL quality - quality assurance framework and defect tracking |  |
| `hummbl-repo-factory` |  |  |
| `hummbl-response-objects` |  |  |
| `hummbl-security-auditor` | HUMMBL security auditor - automated security scanning and compliance c |  |
| `hummbl-skills` | HUMMBL skills registry - agent skill definitions and invocation teleme | ai-governance, ai-safety, multi-agent, python, stdlib-only |
| `hummbl-spacetime` | HUMMBL spacetime models - temporal and spatial reasoning operators |  |
| `hummbl-toolkit` | HUMMBL toolkit - shared utilities across HUMMBL repositories | ai-governance, hummbl, python, stdlib-only, toolkit |
| `hummbl-transparency` | HUMMBL transparency portal - public accountability for governance deci | ai-governance, ai-safety, ai-transparency, python, stdlib-only |
| `hummbl-validation` | Shared validation primitives for the HUMMBL fleet |  |
| `hummbl-voice` | HUMMBL voice - voice consent and safety policy for voice-activated AI |  |
| `hummingbird` |  |  |
| `idp-spec` | HUMMBL Intelligent Delegation Profile (IDP) — deterministic delegation |  |
| `knowledge-as-code` | HUMMBL knowledge-as-code - versioned knowledge artifacts with provenan | ai-governance, hummbl, knowledge-as-code, knowledge-management, python |
| `meeting-archive` | Meeting transcripts and synthesis (Dan & Reuben co-founder syncs) |  |
| `model-routing-as-code` | Define model/provider/local/cloud selection rules, correctness gates,  | ai, governance, model-routing, python, schemas |
| `mtsmu` |  |  |
| `observability-as-code` | Version dashboards, alerts, SLOs, traces, logs, metrics, runbooks, and | governance, monitoring, observability, python, schemas |
| `ollama-mon` |  |  |
| `peptide-check` |  |  |
| `platform` |  |  |
| `professional-history` |  |  |
| `psychedelic-claim-validator` |  |  |
| `representation-independent-software` | Research project: representation-independent software — semantic subst |  |
| `reubenos` | Reuben Bowlby's personal governed counterpart twin — configured on the |  |
| `scavenger-mode` |  |  |
| `tandem-trade` | Multi-asset trading bot with backtesting, per-user Telegram control |  |
| `unified-frameworks` | Governed prior-art corpus and framework definitions for the HUMMBL Uni | frameworks, governance, json-schema, prior-art, schemas |

#### Ruby (2)

| Repo | Description | Topics |
|------|-------------|--------|
| `homebrew-hummbl` | Homebrew tap for HUMMBL CLI tools | brew, homebrew, hummbl, ruby, tap |
| `homebrew-tap` | Homebrew tap for HUMMBL CLI tools | brew, cli, homebrew, hummbl, ruby |

#### Rust (2)

| Repo | Description | Topics |
|------|-------------|--------|
| `agent-tools` | HUMMBL agent tools - reusable tool implementations for AI agents |  |
| `demosmesh` | DemosMesh — mesh networking platform (Rust no_std core + Python govern |  |

#### Shell (16)

| Repo | Description | Topics |
|------|-------------|--------|
| `agent-runtime-governance` | HUMMBL agent runtime governance - execution governance with safety env | ai-agents, ai-governance, governance, hummbl, multi-agent |
| `agg-ops` | Private operating dossier for the Arnall Golden Gregory LLP paralegal  | atlanta, dossier, employment, legal-career, private-ops |
| `autoresearch-reports` | Collected outputs and handoff reports from HUMMBL autoresearch pipelin | ai-research, autoresearch, hummbl, research-pipeline |
| `chat-bus` |  |  |
| `claude-config` | HUMMBL Claude configuration - shared Claude Code settings and agent co |  |
| `fleet-standard` |  |  |
| `github-public-surface-crawl` | HUMMBL public surface crawl - automated audit of externally-visible ar | audit, crawl, github, hummbl, public-surface |
| `hummbl-agent-sdk` |  |  |
| `hummbl-autonomy` |  |  |
| `hummbl-cli` | HUMMBL command-line interface for Base120 model lookup and fleet opera |  |
| `hummbl-foundry` |  |  |
| `hummbl-github-actions` |  |  |
| `lsat-prep` | HUMMBL-governed LSAT study workspace for Reuben and Jenna |  |
| `research-source-packets` | Governed source packets for HUMMBL research provenance | ai-governance, evidence, hummbl, provenance, research |
| `swarm-test-archive` | swarm-test archive — 16 unpushed commits recovered from archived hummb |  |
| `trellis` |  |  |

#### TeX (3)

| Repo | Description | Topics |
|------|-------------|--------|
| `coaching-private` |  |  |
| `hummbl-theory` | HUMMBL theoretical foundations - formal definitions and proofs for Bas | ai-governance, ai-safety, multi-agent, python, stdlib-only |
| `krineia` | HUMMBL Krineia - cryptographic receipt system for skill invocations |  |

#### TypeScript (2)

| Repo | Description | Topics |
|------|-------------|--------|
| `arcana-platform` |  |  |
| `hummbl-library` |  |  |

#### — (49)

| Repo | Description | Topics |
|------|-------------|--------|
| `.github` | HUMMBL organization profile, templates, and governance docs | ai-governance, hummbl, organization-profile |
| `agent-as-code` | Define agents, tools, permissions, prompts, evals, handoffs, and execu | agent-as-code, ai-agents, ai-governance, hummbl, python |
| `agent-control-plane-patterns` | Reference patterns for agent control-plane architecture — permission b | ai-agents, ai-governance, control-plane, hummbl, patterns |
| `agent-evaluation-patterns` | Evaluation patterns for agent behavior, tool use, escalation, evidence | ai-agents, ai-governance, evals, evaluation, hummbl |
| `agent-instruction-format` | Templates and conventions for agent-facing instruction files (AGENTS.m | agents-md, ai-agents, ai-governance, hummbl, instruction-format |
| `agentic-eng-patterns` | Pattern catalog for engineering agentic systems — orchestration, hando | agentic, ai-agents, ai-governance, engineering, hummbl |
| `ai-competition-research` | AI competition research, scans, and entry planning artifacts |  |
| `ai-native-company` |  |  |
| `ai-source-verification` | HUMMBL AI source verification - provenance verification for AI-generat | ai-governance, ai-safety, evidence, hummbl, provenance |
| `atlanta-liberty-directory` | Independent Atlanta-area Libertarian directory and historical research |  |
| `awesome-python-reasoning` | Curated list of Python libraries, tools, and resources for structured  | ai-reasoning, awesome, awesome-list, cognitive-science, decision-making |
| `carnivore-claims-ledger` | Public-bound clean Carnivore Claims Ledger for reviewed claims, eviden |  |
| `claim-evidence-ledger` | HUMMBL claim-evidence ledger - append-only provenance chain for claims | ai-governance, audit, claims, evidence, governance |
| `coaching` | Open-source coaching methodology, programming, and education from Reub |  |
| `compliance-as-code` | Map controls, evidence, attestations, regulatory obligations, and audi | ai-governance, compliance, governance, hummbl, nist |
| `dan-reuben-venture-ops` | Joint venture operations, roadmap, and partner/decision records for Da |  |
| `edge-agent-bench` | HUMMBL edge agent benchmark - performance and safety benchmarks for ed |  |
| `fractional-bench` | HUMMBL fractional benchmark - partial-credit scoring for multi-step re |  |
| `governance-as-code` | HUMMBL governance-as-code - policy-as-code for automated governance en | ai-governance, governance, governance-as-code, hummbl, python |
| `governance-docs` | HUMMBL fleet governance decision artifacts — AARs, decision docs, and  |  |
| `hd-ai-education-internal` |  |  |
| `hd-ai-education-research` |  |  |
| `hummbl-cca-f` | HUMMBL CCA-F - cognitive complexity assessment framework |  |
| `hummbl-corporate` | HUMMBL LLC canonical corporate entity registry, legal filings, banking |  |
| `hummbl-design-docs` | Cross-repo fleet-level design docs — virality models, public-version p |  |
| `hummbl-fractional-bench` |  |  |
| `hummbl-homebrew` |  |  |
| `hummbl-market-lab` | Governed market research, paper trading, calibration, and safe market- |  |
| `hummbl-physical-activity` | HUMMBL physical activity - biomechanics and motor-learning reasoning m |  |
| `hummbl-socials` | Public social distribution surface: strategy, voice, templates, shippe | content, distribution, hummbl, marketing, social-media |
| `hummbl-socials-private` | Private social operations cockpit: drafts, targets, analytics, risk re |  |
| `hummbl-system-prompts` |  |  |
| `hummbl-teams` | HUMMBL team building, partner programs, training curriculum, and outre |  |
| `infrastructure-as-code` | Define cloud, local, network, runtime, and deployment infrastructure a | devops, hummbl, iac, infrastructure-as-code, schemas |
| `jenna-collaboration-routing` | Private canonical routing map for Jenna + Reuben collaboration across  |  |
| `job-search-2026` | Job search tracker, ranked role lists, and application packets for Reu |  |
| `legacy-hummbl-dev-org-profile` | HUMMBL organization profile |  |
| `microsoft-locked-clients-research` |  |  |
| `mintlify-docs` | HUMMBL documentation portal - Mintlify-powered API docs and guides | ai-governance, docs, documentation, hummbl, mintlify |
| `nix` | Nix flakes, overlays, and devShells for HUMMBL tooling | devshell, flakes, hummbl, nix, nixos |
| `packages` | Canonical release index for HUMMBL artifacts, checksums, SBOMs, and pr | checksums, hummbl, packages, provenance, release |
| `peptide-evidence-ledger` | Canonical claims/evidence ledger for peptide safety, efficacy, purity, |  |
| `peptide-lab-ingestion` | Lab ingestion and parsing pipelines for COAs, HPLC, LC-MS, and vendor  |  |
| `policy-as-code` | Express security, compliance, access, and operational policies in exec | ai-governance, compliance, hummbl, policy, policy-as-code |
| `protocol-as-code` | HUMMBL protocol-as-code - versioned communication protocols with schem | ai-governance, hummbl, protocol-as-code, protocols, python |
| `research-and-development` | HUMMBL R&D pipeline - experiment tracking and research cycle orchestra |  |
| `scoop-bucket` | Scoop bucket for HUMMBL CLI tools on Windows | cli, hummbl, scoop, scoop-bucket, windows |
| `security-as-code` | Version threat models, hardening baselines, detection rules, secure de | ai-governance, hummbl, schemas, security, security-as-code |
| `winget-manifests` | Generated and staged winget manifests for HUMMBL CLI releases | hummbl, manifests, package-manager, windows, winget |

### No workflows ever (88)

These repos never had CI. Pure code/docs storage.

| Repo | Language | Description |
|------|----------|-------------|
| `AI-Scientist-v2` | Python | Fork of SakanaAI/AI-Scientist-v2 with HUMMBL patches: Consensus API in |
| `CL4R1T4S` | — |  |
| `G0DM0D3` | TypeScript |  |
| `L1B3RT4S` | — |  |
| `MonitoRing` | Python |  |
| `NATURALIS-FUTURA` | HTML |  |
| `NemoClaw` | — |  |
| `OBLITERATUS` | Python |  |
| `ST3GG` | HTML |  |
| `_between` | — | Fleet canonical forge - Gitea-only isolates from CI/CD |
| `agent-identity-kit` | Python |  |
| `anvil-bin` | Python | Anvil host utility scripts — bus writers, secret managers, fleet tools |
| `apex-nexus-corpus` | Python |  |
| `artifact-compiler` | Python |  |
| `autoresearch-win-rtx` | Python |  |
| `community-resource-hub-studio` | — | Community Resource Hub Expansion Studio v0.1 concept prototype |
| `delta-disaster-assessment` | — | DELTA-based disaster damage assessment models — extending NASA DELTA f |
| `delta-fleet` | PowerShell | Private governance, onboarding, configuration, and operational receipt |
| `eai-research` | — |  |
| `email-ops` | Python | EmailOps program: Phase -1 standing ledger, reviews, and email operati |
| `executive-ops` | Python | Executive OS: Dan/Reuben delivery agreements, privacy boundaries, foun |
| `fleet-manifests` | — |  |
| `fleet-runbooks` | PowerShell |  |
| `gitea-cicd-canary` | — |  |
| `governance-tuple-reference` | Python | Governance Tuple reference implementation — DCT-signed capability toke |
| `hd-multi-model-coach` | TypeScript | Multi-model AI coach + eval harness for Home Depot — 9 models across N |
| `hummbl-120-agents` | Python |  |
| `hummbl-adversarial` | Python |  |
| `hummbl-agi` | Python |  |
| `hummbl-ai-factory` | — |  |
| `hummbl-alignment` | — |  |
| `hummbl-ani` | — |  |
| `hummbl-aspi` | Python |  |
| `hummbl-base120-protocol` | — |  |
| `hummbl-basen` | — |  |
| `hummbl-benchmarks` | — |  |
| `hummbl-bki` | Python |  |
| `hummbl-caes` | — |  |
| `hummbl-commons` | — | HUMMBL shared commons — cohort canons, peak expression measures, readi |
| `hummbl-compass` | Python |  |
| `hummbl-compliance` | — |  |
| `hummbl-content-filter` | Python |  |
| `hummbl-contracts` | Python |  |
| `hummbl-control` | — |  |
| `hummbl-crucible` | Python |  |
| `hummbl-engineering` | — |  |
| `hummbl-experimenter` | Python |  |
| `hummbl-free-models` | TypeScript | Every known free LLM inference endpoint in the world — 1782 entries ac |
| `hummbl-gaas` | — |  |
| `hummbl-gitea-control-plane` | Python |  |
| `hummbl-governance-intelligence` | — |  |
| `hummbl-huaomp` | — |  |
| `hummbl-integrations` | Python | Integration adapters for HUMMBL multi-agent platform — GitHub, Google, |
| `hummbl-intel` | Python |  |
| `hummbl-jepa` | Python |  |
| `hummbl-lattice` | Python | Domain-specific reasoning operator lattices — validation, rating, and  |
| `hummbl-learning-mechanics` | — |  |
| `hummbl-live` | Shell |  |
| `hummbl-living-ledgers` | — |  |
| `hummbl-mcp` | Python | HUMMBL MCP server modules — Python MCP gateway, tools, and protocol ad |
| `hummbl-mesh` | — |  |
| `hummbl-meta-agent-systems` | Python |  |
| `hummbl-mtsmu` | Shell |  |
| `hummbl-paralegal` | TypeScript |  |
| `hummbl-physical-ai` | — |  |
| `hummbl-premortem` | Python |  |
| `hummbl-primitives` | — |  |
| `hummbl-professor` | Python |  |
| `hummbl-reasoning-bench` | — |  |
| `hummbl-rsi` | — |  |
| `hummbl-rubric-templates` | Python |  |
| `hummbl-social-sim` | Python | Fleet-scale governed social simulation harness. Reproducibility measur |
| `hummbl-strategy` | — |  |
| `hummbl-taxonomy` | Python |  |
| `hummbl-telemetry` | Python |  |
| `hummbl-utf` | — |  |
| `hummbl-wargame` | — |  |
| `hummbl-worstcase` | Python |  |
| `kernel` | Python |  |
| `nsca` | Python |  |
| `onward-ops` | Python | Onward operations: protected-person mode, threat model, continuity, an |
| `pliny-lab` | HTML | AI red-team research lab — comprehensive archive of Pliny's work |
| `provider-governance` | Python |  |
| `psi` | Python |  |
| `randy` | Python |  |
| `strategos` | Python |  |
| `vault` | — |  |
| `vendor-skill-fleet` | PowerShell |  |
