# Connected workflow

Use this path for a live, metered watchlist run with Jev. The included scripts process local files. The agent handles collection and classification through authorized tools. A local export review is a separate choice available before a run. Never use it to evade a provider refusal, a closed gate, a budget or a missing approval.

## Collect only what the user requested

1. Confirm the handles, topics, any opt-in saves and the authorized access and spending scope. Use the existing connection. For requested setup consult [SingleBrain's connection instructions](https://gateway.singlebrain.com/llms.txt?sg_template=hook-steal-engine). Use host-supported sign-in. Keep credentials out of chats, scripts, pages and state.
2. Discover the available post reader and its schema, limits and current pricing. [SingleBrain Social data](https://gateway.singlebrain.com/tools/social-data.md) supports looking up a reviewed public Instagram endpoint. A profile keyword search alone does not supply a post history. Another option within authorized scope is [Apify through the gateway](https://gateway.singlebrain.com/tools/apify-actors.md) with the [Instagram Post Scraper input](https://apify.com/apify/instagram-post-scraper/input-schema). For that actor, pass handles as `username` and the per-profile cap as `resultsLimit`. Check the charge cap and any timeout terms first.
3. Page by publication date, accounting for pinned posts and duplicates. Aim for 25 recent posts per creator. Keep a larger authorized sample for the median when available. Record the actual posts available per handle, including zero. Do not imply a full pull if a creator is unavailable. Use a connected, permissioned saves source only on request. Public profile tools cannot supply a person's private saves.
4. Inspect the visuals. Use the [intake format](files.md) with `"mode": "jev"`. Avoid sending unnecessary third-party personal details or user history. Prepare the batch locally. Do not charge to reclassify seen IDs. No new posts means no classifier requests.

## Classify with a verified domain

Check the active [Jev tools](https://gateway.singlebrain.com/tools/jev.md) and an approved domain for this workflow. Confirm its version, labeled cases, evaluation status and how the domain maps results to STEAL, WATCH and SKIP. This distribution contains no hosted domain, API key or assertion of a passing provider evaluation.

- If the gate is stale or closed, run the domain's labeled evaluation first within the approved scope. Respect documented acceptable misses. If the domain, cases, result mapping, evaluation permission or passing gate is unavailable, report the exact gap and stop before classification. A label typed into a file cannot open the gate.
- Send **one request per unseen post** through the gateway. Bundle all four questions about transferability, pattern, topic fit and proof from the [review guide](review.md) in that same request. Use the actual domain verdict. Keep the provider receipt and the returned result keyed to the pending ID. If a batch is interrupted, check receipts before retrying.
- Write `reviews.json` as in [files.md](files.md) with `"mode": "jev"`, `"gate": "passed"` and a real `eval_ref` at the top level plus a distinct `receipt` on every review. The fields are local provenance checks. Verify them with the service first. Write the sample lines and shoot notes for STEALs yourself.
- Record `api_cost_usd` from the classification receipts for that batch. Leave it null if unknown. Keep collection, evaluation, subscription and production costs separate. Never report an estimated rate as an actual charge.

After build, verify `last-run.json` and the links in the page. Carry `promoted` forward alongside the watchlist. If the person wants a cadence, twice weekly is the original suggestion. Treat scheduling and posting as separate actions.
