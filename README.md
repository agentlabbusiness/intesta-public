# Intesta

A business fact passport for people and AI agents. Publish business facts with
their sources; readers can tell what was claimed, what was checked, and whether
a fact is still current. Intesta can refuse when its evidence does not support
an answer.

| I want to… | Start here |
|---|---|
| Register a business for free | [Start free](https://intesta.io/cabinet?plan=free) |
| Browse existing public passports | [Registry](https://intesta.io/registry) |
| Connect an application or agent | [Developer guide](https://intesta.io/developers) |
| Install the open-source MCP connector | [intesta-mcp](https://github.com/agentlabbusiness/intesta-mcp) |
| Connect an n8n workflow | [n8n integration guide](docs/n8n.md) |
| Understand evidence and refusals | [Response contract](https://intesta.io/docs) |

Free business onboarding uses a code sent to your email. Register a domain
to create an A0 claim. Prove control to reach A1; A1 verifies domain control,
not the truth of every fact in a passport. Self-service A0 drafts are not
public before A1; separately sourced public records can have an A0 claim.
See [plans and limits](https://intesta.io/pricing).

## Screenshots

### Homepage on mobile

[![Intesta mobile homepage with Start free, Try the API and GitHub docs](docs/images/intesta-home-mobile.png)](https://intesta.io/)

### Business plan picker

[![Intesta business plan picker showing domain verification and the public fact passport](docs/images/intesta-free-plan.png)](https://intesta.io/pricing)

### Developer guide on desktop

[![Intesta developer guide showing the public HTTP API and MCP](docs/images/intesta-developer-guide.png)](https://intesta.io/developers)

These are screenshots of public pages. Follow each image to open its live page.

## Test a read without an account

```sh
curl -fsS https://intesta.io/api/v1/entities/intesta.io/facts
curl -fsS 'https://intesta.io/api/v1/check-trust/intesta.io?purpose=data_share'
curl -fsS https://intesta.io/api/v1/trust-ladder
```

Public reads do not require a key. For keyed use, start with
[Agent Free](https://intesta.io/cabinet?plan=agent_free). To connect a compatible
MCP client, use `https://intesta.io/mcp` (Streamable HTTP), or install the
[local stdio connector](https://github.com/agentlabbusiness/intesta-mcp).
See the [current quotas and HTTP routes](https://intesta.io/developers).
Check entity verification and the source, evidence status and freshness of
each individual fact separately. HTTP 200 does not mean evidence was found.

## Intesta integrates with n8n

Use the built-in HTTP Request node today. The [importable workflow](examples/n8n/facts-or-review.json) separates fresh fact results, cases for review, and request failures. It does not need the dedicated community package. See [setup and current availability](docs/n8n.md).

**Approved by n8n.** n8n approved version 0.1.4. The [package is available on npm](https://www.npmjs.com/package/n8n-nodes-intesta) for self-hosted n8n. The public listing and in-editor installation on n8n Cloud are pending n8n’s rollout.

## Examples and benchmarks

- [SmoozyPool](https://intesta.io/e/smoozypool.es) is a public mining-pool
  data example. The public passport showed **A1 domain control** on 7 December 2026;
  that does not verify each fact. Its source lists separate configurations for
  SOLO and PPLNS, not one payout scheme per coin.
- [August case study](https://intesta.io/benchmark): one pool, ten questions,
  same scored accuracy in both arms (9/10), different failure modes.
- [September RAG benchmark](https://intesta.io/benchmark-rag): dated
  comparison with downloadable JSONL and explicit limitations.
  The reported numbers apply to that benchmark, not to all businesses.

## Read more

- [Business quickstart and sharing a badge](docs/business-quickstart.md)
- [HTTP and MCP integration guide](docs/developer-quickstart.md)
- [n8n workflow and routing guide](docs/n8n.md)
- [Benchmark evidence and limitations](docs/benchmarks.md)

Product documentation only. This repository does not contain Intesta's
private service code, credentials or production configuration.


For HTTP and MCP consumers that use `check_trust` to gate an automated step, follow the [signed decision validation rules](docs/trust-decision-validation.md).
