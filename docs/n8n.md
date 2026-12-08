# Intesta integrates with n8n

## Start with built-in nodes

1. Download [Facts or review](../examples/n8n/facts-or-review.json) using GitHub’s download control, then import it from file in n8n.
2. Open **Ask Intesta**. It posts an example question to the public `smoozypool.es` passport; no key is included. Only send prompts suitable for a public endpoint.
3. Execute manually and inspect the branch. The deliberately unsupported default question should route to **Review fact result**, not **Use facts**. The workflow does not send an email or change external records.

| Branch | What it means |
|---|---|
| Use facts | Intesta returned a fresh supported answer under the example's evidence-class filter. Review the evidence class and source before relying on it; `owner_claimed` does not mean independently verified. |
| Review fact result | The service responded, but the result was refused, stale, unsupported or did not match the evidence filter. A refusal does not establish that the claim is false. |
| Report request failure | HTTP or transport failure, including a timeout. Do not treat it as an attestation verdict. |

To adapt it, edit the domain in the URL and the JSON body `{"question":"…","channel":"agent"}` in [HTTP Request](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/). Keep the 15-second timeout and separate error output, and review the [API response contract](https://intesta.io/docs). For decisions requiring independent evidence, tighten the branch to the evidence class your policy requires; never infer authority from an HTTP status or domain-control level.

## Connect over MCP

An n8n version with Streamable HTTP support can connect its [MCP Client Tool](https://docs.n8n.io/integrations/builtin/cluster-nodes/sub-nodes/n8n-nodes-langchain.toolmcp/) to `https://intesta.io/mcp`. Use `entity_domain` for native `ask` and `get_passport`; check the discovered schema for each tool. If the client only supports legacy SSE, use the built-in HTTP workflow instead.

## Dedicated community node

The [n8n-nodes-intesta source repository](https://github.com/agentlabbusiness/n8n-nodes-intesta) is public; use its status for the dedicated node. The integration above works without it. A public repository, an npm listing and official n8n verification are three different milestones.
