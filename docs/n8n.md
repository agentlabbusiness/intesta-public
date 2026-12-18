# Intesta integrates with n8n

## Start with built-in nodes

1. Download [Facts or review](../examples/n8n/facts-or-review.json) using GitHub’s download control, then import it from file in n8n.
2. Open **Ask Intesta**. It is inactive on import and defaults to the reserved address `fixture.example`, so a manual run will not query a production passport. No key is included.
3. Before executing, replace the endpoint with a test fixture or use a passport you operate and expect to receive notifications for. An unanswered live public question can create an owner-cabinet entry and trigger an Intesta email. For testing refusal routing without notifying an owner, use a test endpoint returning `{"outcome":"refused_not_attested","reason":"no_matching_fact","refused":true,"stale":false,"facts":[],"answer":null}`. It should route to **Review fact result**.

| Branch | What it means |
|---|---|
| Use facts | Intesta returned a fresh supported answer under the example's evidence-class filter. Review the evidence class and source before relying on it; `owner_claimed` does not mean independently verified. |
| Review fact result | The service responded, but the result was refused, stale, unsupported or did not match the evidence filter. `no_matching_fact` means no eligible visible match, not that the claim is false or that no nonpublic record exists. |
| Report request failure | HTTP or transport failure, including a timeout. Do not treat it as an attestation verdict. |

To adapt it, edit the domain in the URL and the JSON body `{"question":"…","channel":"agent"}` in [HTTP Request](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/). Keep the 15-second timeout and separate error output, and review the [API response contract](https://intesta.io/docs). For decisions requiring independent evidence, tighten the branch to the evidence class your policy requires; never infer authority from an HTTP status or domain-control level.

Ask returns eligible, visible facts under the applicable freshness policy. Inspect each fact’s `evidence_class` / `attestation_status`: `auto_collected`, `owner_claimed`, `document_backed`, or `independently_verified`. The built-in example routes `auto_collected` to review even when the API returns `answered`. An `answered` outcome, A1+, freshness, or a valid signature alone does not establish independent verification of a specific fact. Treat observation freshness, answer availability and independent evidence verification as separate checks; see the [isolated T09/T11 results](benchmarks.md#external-recency-gate-comparison).

## Connect over MCP

An n8n version with Streamable HTTP support can connect its [MCP Client Tool](https://docs.n8n.io/integrations/builtin/cluster-nodes/sub-nodes/n8n-nodes-langchain.toolmcp/) to `https://intesta.io/mcp`. Use `entity_domain` for native `ask` and `get_passport`; check the discovered schema for each tool. If the client only supports legacy SSE, use the built-in HTTP workflow instead.

## Dedicated community node

**Approved by n8n.** n8n approved version 0.1.4. The [package is available on npm](https://www.npmjs.com/package/n8n-nodes-intesta) for self-hosted n8n. The public listing and in-editor installation on n8n Cloud are pending n8n’s rollout.

On self-hosted n8n, go to **Settings → Community nodes → Install** and enter `n8n-nodes-intesta`. The node provides Search, Get Facts, Get Passport and Ask without Intesta credentials. The community node uses REST for all four operations. Get Passport calls `GET /api/v1/entities/{domain}/passport` and returns the signed public passport when available; the node does not independently verify the signature. The built-in routes above remain available without this package.

[Source and usage](https://github.com/agentlabbusiness/n8n-nodes-intesta) · [Publication record](https://github.com/agentlabbusiness/n8n-nodes-intesta/actions/runs/48512133815).


If you gate an automated step with Intesta’s separate HTTP/MCP `check_trust` operation, follow the [signed decision validation rules](trust-decision-validation.md). The dedicated community node does not expose a `check_trust` operation.
