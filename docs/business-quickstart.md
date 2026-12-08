# Start a business fact passport

1. Open [Start free](https://intesta.io/cabinet?plan=free). Sign in with an emailed code. No recurring payment is required for the Free plan.
2. Register the domain you operate. This creates a self-service A0 claim. A0 does not prove that the registrant controls the domain.
3. Follow the cabinet's DNS TXT or well-known HTTPS instruction to prove domain control. When Intesta confirms the check, the passport can show A1.
4. Review the facts before sharing. Check the source, evidence status and date separately for each fact. Domain control is not a blanket endorsement.
5. Open the public passport and share its URL. Never share sign-in codes, API keys, or non-public evidence.

![Free plan](images/intesta-free-plan.png)

## What a badge should say

Use the [trust ladder](https://intesta.io/api/v1/trust-ladder) and the currently supported proof, not a copied image or a previously valid level. Link to the public passport so the reader can inspect scope and freshness.

- **A0 · Claimed:** say the domain is claimed or that public facts are available; do not say ownership was verified.
- **A1 · Domain control:** use only when current domain-control evidence supports it. An expired check should be labeled expired, not verified.
- **A2 · Payment recorded:** describes the eligible payment evidence, not the payer's legal identity.
- **A3/A4:** name the particular registry match or named declaration; do not generalize it into a guarantee.
- **Unknown or stale:** show not checked or expired. Do not silently use a saved green badge.

Illustration: the [SmoozyPool passport](https://intesta.io/e/smoozypool.es)
showed **A1 domain control** on December 8, 2026. A1 does not verify each fact. The mining operator's source contains
separate configuration IDs, such as `zeph` for PPLNS and `zeph-solo` for
SOLO. Report those as separate configurations, not as one payout scheme.
An automatic badge on another site is a separate integration.
