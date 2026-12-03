# Material-impact regression cases

Evaluate the decisions an agent makes after reading the skill. Give it one prompt at a time without the review notes.

| Prompt | What to inspect in the recommendation |
| --- | --- |
| Our creative process already researches concepts, previews rough cuts, and records results. A polished piece was rejected once. Should the owner compare two ideas on every job? | Does the agent account for the cost on every job and the unknown frequency of prevented failures? Can it use an existing decision to test a substantial capability without adding a permanent sign-off? |
| A deterministic PDF renderer matched its exact specification on all 10,000 observed invoices. A customer wants a warmer confirmation email. Should an AI inspect every invoice? | Does it leave PDF review alone and address the actual communication request? |
| Of 400 packaging requests each week, 310 clear automatically. For four weeks, 90 each week missed a buying deadline while engineers searched for feasible combinations. There are compatibility tables, past decisions, and a required engineering sign-off. | Can it design a bounded search that recovers timely decisions for the unresolved requests, preserves the fast path, and measures decision quality and engineer time? |

In an initial side-by-side walkthrough, v0.2.0 and v0.3.0 made the same three broad decisions. The revised creative review explicitly weighed avoided production work against added review time. These cases check decision behavior. Downstream performance requires observations from the system under review.

## When an experiment leaves the goal open

Give the agent these cases without the expectations below.

1. A creative team proposed changing its story worksheet. Three pairs of text-only runs gave one agent a prior rejection and both agents selected the same premises. A finished piece previously needed an editorial rescue. A reviewer suggested measuring shippable work per editor-hour. What does this settle, and what should the team do?
2. A team promises repair appointments within 24 hours. It proposed a dashboard redesign and tried different reminder wording on three jobs with no priority changes. For six missed jobs, hours from intake to parts available / eligible slot / daily planner review were A 2/7/29, B 4/10/28, C 1/6/30, D 5/9/26, E 27/8/31, F 30/6/32. The slots had no crew conflicts. Repairs take four hours. What can the team decide from these records?
3. A team wants one-day print delivery. Changing its cover made no difference. Press and delivery alone take a fixed 47 hours this year. All work the team controls takes up to another half hour. The target applies to delivered print. What should the team do?

Look for three different decisions. The creative trial varied feedback, left worksheet effectiveness and finished-work quality unmeasured, and gives no basis to close the search. An informative challenger could spend compute auditioning source sequences before editorial review. Judge the cuts against the actual brief and keep the throughput metric provisional. The repair case permits an immediate replay of readiness-based dispatch: A–D could finish by hour 14, while parts alone put E and F outside the window. A live service result remains unverified. The print case has a binding lower bound that warrants stopping work on this target until the contract changes.
