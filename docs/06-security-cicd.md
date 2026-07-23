# 06 - Security and CI/CD

Agents combine probabilistic reasoning, external data, tools, and identities. Treat each boundary independently.

## Identity and RBAC

Use identity, not embedded keys:

- Local developers authenticate with Azure CLI and `DefaultAzureCredential`.
- Hosted agents use managed identity.
- GitHub Actions uses workload identity federation through OIDC.
- Runtime consumers use the least-privilege Foundry role that permits invocation.

Control-plane roles such as Owner and Contributor do not automatically grant Foundry data-plane actions. Validate both planes.

## Tool authorization

The model is not an authorization system.

Every state-changing tool should:

1. Authorize the caller and target resource.
2. Validate typed inputs and business rules.
3. Require human approval where appropriate.
4. Use idempotency keys for repeatable requests.
5. Record an audit event.
6. Return explicit success or failure.
7. Avoid placing secrets or unnecessary personal data in model context.

## Prompt injection and guardrails

Use layered controls:

- System instructions and task boundaries.
- Prompt Shields for user and document attacks.
- Content filters.
- Task-adherence or policy evaluators.
- Tool allowlists and approval.
- Retrieval authorization.
- Output validation.
- Rate, token, and time budgets.

Guardrails do not replace authentication, authorization, validation, or human approval.

## Knowledge and IQ boundaries

- A shared agent managed identity grants service-level access; it does not automatically trim results to the current user.
- Foundry IQ user-specific results require supported knowledge-source permissions plus explicit ACL synchronization or source-native enforcement and caller identity propagation.
- Fabric IQ and Work IQ integrations are preview and can process data outside the Azure compliance boundary under their applicable service terms.
- Retrieved documents and MCP output are untrusted input. Apply prompt-injection defenses and evaluate hostile content embedded in sources.

## GitHub Actions deployment

The transparent example in `.github/workflows/deploy-foundry.yml`:

- Runs only through `workflow_dispatch`.
- Targets only `dev` or `staging`; it deliberately does not implement production promotion.
- References a named GitHub environment; administrators must configure its protection rules.
- Requests `id-token: write` and `contents: read`.
- Authenticates azd with a federated credential.
- Installs `microsoft.foundry`.
- Runs repository validation before `azd up`.
- Makes smoke invocation and evaluation explicit opt-ins.
- Requires a committed, project-registered recipe under `src/foundry-advisor/`.
- Names the evaluation run uniquely, exports that exact run's result counts, and fails the job when any configured criterion fails or errors.

Configure environment variables:

- `AZURE_CLIENT_ID`
- `AZURE_TENANT_ID`
- `AZURE_SUBSCRIPTION_ID`
- `AZURE_ENV_NAME`
- `AZURE_LOCATION`
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`
- `TOOLBOX_ENDPOINT` when the optional toolbox mapping is enabled in `azure.yaml`

These identifiers are not passwords, but environment scoping and protection still matter. The workflow only references a named environment; repository administrators must create it and configure reviewers, deployment branches, and environment-scoped OIDC trust. This public repository does not assume those controls already exist.

Create a separate production promotion workflow only after you can identify and promote the exact agent version that passed staging smoke tests and evaluation. Do not copy this workflow and relabel the environment as production.

The supported bootstrap is:

```powershell
azd pipeline config
```

It can create the service principal or federated setup, repository variables, and a generated deployment workflow. Review generated permissions and scopes before use.

## Deployment gates

Recommended production flow:

1. Lint, compile, unit test, and repository validation.
2. Dependency review.
3. Build or package.
4. Deploy to a non-production environment.
5. One remote smoke test.
6. Regression evaluation against a fixed dataset.
7. Human approval.
8. Production deployment.
9. Post-deploy health and quality check.
10. Monitoring and rollback readiness.

Do not run billable evaluations on every pull request unless the team accepts the cost, latency, and possible judge variance.

## Supply-chain controls

- Pin GitHub Actions to reviewed commit SHAs where practical.
- Review external agent skills and MCP servers as executable dependencies.
- Use dependency review, secret scanning, and code scanning.
- Keep package lower bounds current and use a lock or constraints strategy for production.
- Separate tool-read permissions from tool-write permissions.
- Do not let a Copilot cloud-agent setup workflow authenticate to production by default.

## Network isolation

Private networking changes how developers, hosted runners, MCP servers, and Foundry control surfaces reach the project. Choose the network architecture before CI/CD design.

For private projects, use runners with the required private network path and DNS. Do not work around public-access failures by exposing secrets or opening broad network rules.

Continue to [Foundry use cases](07-use-cases.md).
