# Security policy

## Reporting

Report vulnerabilities through GitHub private vulnerability reporting when it is enabled for the repository. Do not open a public issue containing exploit details, credentials, tenant information, or customer data.

## Security boundaries

- Local development authenticates with developer identity through Azure CLI and `DefaultAzureCredential`.
- Hosted deployment uses managed identity and Microsoft Entra ID.
- GitHub Actions deployment uses workload identity federation through OIDC.
- Secrets and resource-specific values belong in Azure Developer CLI environments, GitHub environments, or a secret store, never tracked files.
- Side-effecting tools require explicit approval, least privilege, idempotency, and audit logging.
- MCP servers and agent skills are executable trust boundaries. Review their instructions, code, tool allowlists, authentication, and data handling before use.
- Foundry IQ permission-aware claims require supported source ACLs and caller identity propagation; a shared agent identity is not end-user authorization.
- Fabric IQ and Work IQ integrations require a separate review of user consent, compliance boundaries, tenant governance, and applicable service terms.

## Supported versions

This educational repository tracks the current Python 3.13 and Foundry hosted-agent path documented in `docs/sources.md`. Preview APIs can change without compatibility guarantees. Security fixes should target the current default branch.
