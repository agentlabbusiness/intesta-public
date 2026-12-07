# Read Intesta through HTTP or MCP

Run [the read-only smoke check](../examples/public-read.sh) with curl. It uses
public data and never sends credentials or registers a domain. Stable paths:

- `GET /api/v1/entities/{domain}/facts`: facts, source references and freshness.
- `GET /api/v1/check-trust/{domain}?purpose=data_share`: policy verdict and evidence scope; unknown is not the same as failed.
- `GET /api/v1/trust-ladder`: current verification definitions.
- `GET /api/v1/plans`: current published plan catalog.
- `POST /api/v1/entities/{domain}/ask`: evidence-grounded answer or an explicit refusal. HTTP 200 on its own does not indicate a successful answer; inspect the fields documented in the [response contract](https://intesta.io/docs).

Connect a compatible MCP client to `https://intesta.io/mcp` over Streamable
HTTP, or see [the MIT-licensed local connector](https://github.com/agentlabbusiness/intesta-mcp)
for stdio setup. Account keys are optional for public reads; services with
key requirements and metered limits are described in the [developer guide](https://intesta.io/developers).
Do not embed API keys in URLs, public repositories or screenshots.

To verify a published signature, use the public key and canonical contract
described in [Intesta's agent guide](https://intesta.io/llms.txt). A valid
signature protects provenance and integrity of the response, not the
truth of an owner claim or third-party source.
