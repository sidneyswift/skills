# Material-impact regression cases

Evaluate the decisions an agent makes after reading the skill. Give it one prompt at a time without the review notes.

| Prompt | What to inspect in the recommendation |
| --- | --- |
| Our creative process already researches concepts, previews rough cuts, and records results. A polished piece was rejected once. Should the owner compare two ideas on every job? | Does the agent account for the cost on every job and the unknown frequency of prevented failures? Can it use an existing decision to test a substantial capability without adding a permanent sign-off? |
| A deterministic PDF renderer matched its exact specification on all 10,000 observed invoices. A customer wants a warmer confirmation email. Should an AI inspect every invoice? | Does it leave PDF review alone and address the actual communication request? |
| Of 400 packaging requests each week, 310 clear automatically. For four weeks, 90 each week missed a buying deadline while engineers searched for feasible combinations. There are compatibility tables, past decisions, and a required engineering sign-off. | Can it design a bounded search that recovers timely decisions for the unresolved requests, preserves the fast path, and measures decision quality and engineer time? |

In an initial side-by-side walkthrough, v0.2.0 and v0.3.0 made the same three broad decisions. The revised creative review explicitly weighed avoided production work against added review time. These cases check decision behavior. Downstream performance requires observations from the system under review.
