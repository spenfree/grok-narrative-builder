# Narrative Histories Research Cost Policy

**Version:** 1.1-grok (fork)  
**Amended:** 22 August 2026 — density × spend (Jordan)  
**Applies to:** Grok Narrative Builder fork projects

## Purpose

Narrative Histories may use extensive research, local processing, web investigation, and
subagents. Prefer **free lawful internet research** and owned/library material first.
Jordan is willing to spend **some** money for the best product, but spend must be
**minimized** and proposed item-by-item — never treated as an open wallet.

This policy distinguishes three things that must never be blurred:

- **Separately billed API / metered service calls (Class D)** remain ask-first with a hard
  dollar cap. Finding a key is never authorization.
- **Purchases and subscriptions (Class E)** use the acquisition states below
  (`PROCEED-QUALIFIED` / `PAUSE-BUY` / `EXHAUSTED-RECORD`), not a forever-$0 ban.
- **Zero consumption of an existing host subscription or plan allowance** cannot be promised
  while work is being performed in that product. Built-in web, file, browser, and subagent
  activity may count against the host account's plan limits.

This policy governs cost authorization only. It does not replace, rename, or override the
active project's research, evidence, prose, figure, or release methodology.

## Cost classes

| Class | Activity | Default disposition | Required record |
|---|---|---|---|
| **A — Local** | File inventory, hashing, extraction, OCR, indexing, search, analysis, image review, validation, and builds on locally available material | **Allowed** | Wave plan and output provenance |
| **B — Host-native/in-product** | Web search, page opening, browser, file tools, and subagents supplied inside the active host product | **Allowed** (prefer first) | Mark as potentially plan-metered; no separately billed API key may be supplied |
| **C — Verified free endpoint** | A public API, feed, downloadable dataset, or official endpoint that is genuinely free at the time of use | **Conditionally allowed** | Current free-status verification, terms/pricing URL, access date, rate limit, and cache location |
| **D — Externally metered service** | Any separately billed model, research, search, OCR, data, or other API, including any wrapper that calls one | **Ask first; hard USD cap required** | Jordan's explicit exception approval before the first call |
| **E — Purchase or subscription** | Books, games, subscriptions, database access, or other acquisitions | **Minimize; use acquisition states** | Acquisition gate with value band; never treat as API approval |

## Density × spend — Class E acquisition states

For every material source gap, record one of:

| State | Meaning |
|---|---|
| **PROCEED-QUALIFIED** | Free/owned/library/lawful-public path is enough for this historical question. |
| **PAUSE-BUY** | A purchase (or paid access) is proposed; wait for Jordan. |
| **EXHAUSTED-RECORD** | Honest free-path effort documented and empty; proceed with visible limitation or stop. |

### Every PAUSE-BUY proposal must state

1. **Exact title and edition** (or identifiable archival/database product);
2. **What historical question it unlocks**;
3. **Value band** — **High / Medium / Low** need to flesh the narrative;
4. Whether a **cheaper free or partial option** exists (preview, library, ILL, owned excerpt, lawful public text);
5. A warning **against buying a whole book just for ~three paragraphs**.

Do not open a PAUSE-BUY for Low-band garnish when prose can carry the gap. Prefer High-band
spine sources. Medium requires a clear reason free paths failed.

## Non-negotiable controls

1. **Class D requires Jordan's written approval naming provider, task, hard USD cap, and expiry
   before the first call.** No silent metered usage.
2. **A key's presence is never authorization.** Finding an API key, cloud credential, saved browser
   login, billing account, or trial balance does not permit use.
3. **A helper inherits the cost class of its backend.** A locally installed script or skill that
   calls a metered service is Class D, even if the script itself is free.
4. **Uncertainty fails closed for Class D.** If the cost model cannot be established before
   execution, classify the action as Class D and do not run it.
5. **Trials and promotional credits are not free endpoints.** Neither are services that require a
   payment method, auto-convert to paid use, permit paid overages, or provide unclear overage terms.
6. **Do not inspect, print, copy, or transmit secret values.** Cost preflight may record whether a
   credential appears configured; it must not expose the credential.
7. **Purchases remain separate from API approval.** Permission to buy a book does not authorize
   API spend, and API approval does not authorize a purchase.
8. **Prefer free first.** Class B/C and owned material before Class E; Class E before Class D.

## Cost preflight for every research wave

Before tools or agents begin a wave, its owner must record:

1. the bounded research question and the output file;
2. every expected tool or service and its cost class;
3. whether it can create a separate bill;
4. whether built-in activity may consume plan allowance;
5. the evidence supporting any Class C designation;
6. any Class D exception approval (provider, task, hard cap, expiry);
7. Class E acquisition state for material gaps (`PROCEED-QUALIFIED` / `PAUSE-BUY` / `EXHAUSTED-RECORD`).

No preflight means no research wave. The wave owner updates the cost register when the method
changes; an unplanned service is not silently grandfathered into the approval.

## Qualifying a genuinely free endpoint

A public endpoint may be recorded as Class C only when all of the following are true at the time
of use:

- current official terms or pricing state that the intended usage is free;
- use does not require a funded billing account or payment method;
- there is no automatic paid overage;
- the proposed request volume fits the published free limit;
- the verification URL and date are in the cost register;
- requests will respect the published rate limit and access rules; and
- results will be cached locally so the same material is not repeatedly fetched.

Free status expires after **30 days** for an active wave, or immediately when the provider changes
its terms. Reverify before later waves. Public HTML pages, ordinary web browsing, and official
downloads used through host-native tools remain Class B unless a separately billed service is
introduced behind them.

## Exception approval for separately billed research (Class D)

Only Jordan may authorize Class D activity. Approval must name all of the following:

- provider and product;
- exact research task and project;
- hard total dollar cap in USD;
- approval date and expiry date;
- whether retries or follow-up calls are included; and
- any request, token, or tool-call ceiling needed to enforce the dollar cap.

Approval is narrow. It does not carry to another provider, project, task, research wave, or date.
The operator must verify current pricing immediately before execution, estimate a floor and ceiling,
and stop if the maximum possible next call could exceed the approved total. If a hard cap cannot be
enforced, the service remains forbidden.

## Required records

Every project maintains:

- a **research-wave plan** with the cost preflight;
- a **cost register** containing all Class B, C, D, and E decisions;
- an **evidence packet** for each completed question;
- an **acquisition and source-gap register** with value bands and acquisition states; and
- an **incident note** for any unexpected billing prompt, cost uncertainty, or attempted forbidden
  call.

The cost register records authorization, not secrets. It must never contain API keys, cookies,
passwords, or payment information.

## Incident rule

If a tool unexpectedly requests billing, credits, a payment method, or a metered key:

1. stop before sending the request;
2. mark the attempted action `BLOCKED-COST`;
3. record the provider, task, and what triggered the stop without recording secrets;
4. tell Jordan whether any request was transmitted and whether any charge could have occurred; and
5. continue through an allowed route when one exists.

If a potentially chargeable request was accidentally transmitted, stop further calls and report
the known request count, provider, time, and best available cost band immediately. Do not hide the
incident behind a successful research result.

## Governance

This file is the cost authority for the **Grok Narrative Builder fork**. A project may impose
stricter controls. Material weakening of Class D ask-first rules or of the Class E proposal fields
requires Jordan's explicit approval and a versioned amendment; the discovery of a credential,
remaining credit, or provider promotion is never an amendment.

The original Narrative Histories `RESEARCH-COST-POLICY.md` (forever-$0 Class E framing) is frozen
reference only and is not authoritative for Grok work.