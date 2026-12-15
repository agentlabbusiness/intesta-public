# Validate signed Intesta trust decisions

This rule applies to HTTP `GET /api/v1/check-trust/{domain}?purpose=…` and MCP `check_trust`. Verify the original decision object, not a rendered summary, and apply the same policy whichever transport carried it.

## What the fields mean

- **A1** proves control of the registered domain. It does not certify every fact.
- **`verdict: "sufficient"`** means the reported level meets the threshold of the named purpose profile. It is not approval to execute an action and does not imply fresh evidence.
- **`effective_expiry`** is a fact’s earlier applicable cutoff: an explicit expiry, or its category freshness budget added to its last verification time (falling back to its validity start).
- **`expires_at`** on a trust decision is the earliest available freshness cutoff across its included public facts, not a separate TTL for the signature, decision, or domain attestation. It can be null. **`signed_at`** records signing time and is not a substitute for expiry.

## Required checks before automated admission

1. Reject transport failures, missing or malformed decisions, and an untrusted key. Verify Ed25519 over the full canonical decision object excluding only `signature`, against the [Intesta verification key](https://intesta.io/.well-known/intesta-key). Preserve signed fields; do not strip fields before verifying. Do not trust a key supplied by the payload.
2. Require the exact intended domain, purpose and policy profile, a known and attested subject, `sufficient`, and the minimum level configured for the action. Validate that the signed timing and other required binding fields meet your policy.
3. Require a timezone-aware, parseable `expires_at`. Admit only while **`now < expires_at`**. Missing, null, malformed, past or exactly equal expiry means no automated admission. Do not derive a substitute from `signed_at`. Apply your application's authorization separately.
4. Escalate an inconclusive result or fetch a new decision when appropriate; fetching the same stale evidence again does not refresh it.

Illustrative client pseudocode (delegates cryptography and binding to trusted validators):

```text
if not verify_intesta_signature(original_decision, trusted_intesta_keys):
    return DENY
if not matches_local_policy(original_decision, expected_domain, purpose, profile):
    return DENY
expiry = parse_timezone_aware_timestamp(original_decision.expires_at)
if expiry is invalid or utc_now() >= expiry:
    return DENY
return CONTINUE_TO_APPLICATION_AUTHORIZATION
```

For example, an A1 decision for `data_share` can still show `sufficient` with `expires_at: "2026-12-15T12:00:00Z"`. Assuming all other checks pass, it meets the time gate at 11:59:59Z but not at 12:00:00Z. This consumer rule changes neither the HTTP/MCP response schema nor category freshness budgets.
