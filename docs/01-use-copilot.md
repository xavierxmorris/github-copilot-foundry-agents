# 01 - Use GitHub Copilot as the development team

This repository uses distinct Copilot customization layers rather than one oversized instruction file.

## Customization map

| Capability | Repository location | When it applies |
|---|---|---|
| Repository instructions | `.github/copilot-instructions.md` | Broad guidance for repository work |
| Path instructions | `.github/instructions/*.instructions.md` | Only files matched by `applyTo` |
| Agent instructions | `AGENTS.md` | Agent-oriented repository guidance |
| Custom agents | `.github/agents/*.agent.md` | Specialized roles selected or delegated |
| Prompt files | `.github/prompts/*.prompt.md` | Reusable, user-invoked IDE tasks |
| Agent skills | `.github/skills/<skill>/SKILL.md` | Loaded when a task matches the skill description |
| Cloud-agent setup | `.github/workflows/copilot-setup-steps.yml` | Prepares Copilot's ephemeral development environment |

Applicable path-specific instructions have higher repository precedence than repository-wide instructions, which have higher precedence than `AGENTS.md`. Avoid conflicts between these layers.

## Custom agents

Repository-level custom agents live in `.github/agents` and use Markdown with YAML frontmatter.

- `foundry-architect`: read-only architecture and risk analysis.
- `foundry-builder`: implementation and local validation; manually selected to avoid unintended execution.
- `foundry-evaluator`: evaluation datasets, rubrics, and quality gates.

Custom agent tool lists are allowlists. Omitting `tools` enables all available tools; an empty list disables tools. Keep high-impact agents manually invocable and grant only the tools they need.

In GitHub Copilot CLI, custom agents can be selected with the `/agent` command. On GitHub.com, select the agent in the Copilot agents interface or when assigning a task.

## Prompt files

Prompt files in `.github/prompts` are public preview and currently available in VS Code, Visual Studio, and JetBrains IDEs. They are invoked manually as slash commands.

This repository provides:

- `/design-foundry-agent`
- `/design-knowledge-layer`
- `/assess-production-readiness`
- `/add-foundry-tool`
- `/prepare-foundry-deployment`
- `/create-foundry-evaluation`

Use prompt files for repeatable tasks, not always-on policy. Keep mandatory safety and validation rules in repository instructions.

## Agent skills

Agent skills are portable folders containing a required `SKILL.md` and optional scripts or references. Copilot decides when a skill is relevant from its `description`.

This repository's `foundry-agent-lifecycle` skill encodes the end-to-end design, implementation, evaluation, and deployment sequence. It deliberately does not pre-approve shell execution.

Before installing an external skill:

1. Run `gh skill preview OWNER/REPOSITORY SKILL`.
2. Review `SKILL.md`, scripts, hidden instructions, network access, and requested tools.
3. Pin a trusted version when reproducibility matters.
4. Do not pre-approve shell tools unless the entire skill is trusted.

`gh skill` requires GitHub CLI 2.90 or later and remains public preview.

## Copilot cloud-agent environment

`.github/workflows/copilot-setup-steps.yml` must contain a single job named `copilot-setup-steps`. It installs Python 3.13 and development dependencies before Copilot starts work.

The setup workflow intentionally does **not** authenticate to Azure. Unit tests and repository validation must work without cloud credentials. Add Agents secrets or Azure access only for a deliberate cloud-agent scenario with a reviewed threat model.

## MCP: two different integration points

Do not confuse:

1. **GitHub Copilot MCP configuration** - gives Copilot development and review agents access to external tools.
2. **Microsoft Foundry MCP tools or Toolbox** - gives the runtime agent access to external tools.

For repository-level Copilot MCP, administrators configure JSON under **Settings > Copilot > MCP servers**. GitHub and Playwright MCP servers are enabled by default for cloud agent. Additional servers run autonomously after configuration, so allowlist read-only tools and use `COPILOT_MCP_` secrets or variables.

Copilot cloud agent and code review currently support MCP tools, not MCP resources or prompts, and do not support remote OAuth-based MCP servers.

## Effective task pattern

1. Use `/design-foundry-agent` or `foundry-architect`.
2. Use `/design-knowledge-layer` when the task involves enterprise documents, analytics, or Microsoft 365 context.
3. Review the assumptions and non-goals.
4. Select `foundry-builder` for the smallest implementation.
5. Select `foundry-evaluator` for behavioral coverage.
6. Use `/prepare-foundry-deployment` before any Azure change.
7. Review and own all generated code, permissions, and deployment output.

Continue to [Build the reference agent](02-build-agent.md).
