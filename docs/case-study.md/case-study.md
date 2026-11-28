# Saybe case study

## The product in one paragraph

Saybe is a writing agent built by Nirmeet Rao, live at saybe-writing-agent.replit.app and presented on his portfolio at nirmeetrao.com. It helps a person know what to say in a conversation. The person states a goal, brings the messages or context that matter, and receives a suggested natural opener in their own voice. As replies arrive and change what is possible, Saybe adapts the next move. It works across email, dating, and LinkedIn conversations.

## The design choice that defines it

Saybe never sends for you. Every word stays yours to edit and send. That choice keeps authorship with the person, and it matters for three reasons.

1. Voice. A suggestion is a draft, and the person edits it until it sounds like them, not like a tool.
2. Judgment. Only the person can weigh timing, relationship, and risk before a message goes out.
3. Trust. A tool that drafts but never sends cannot put words in front of another person that its user never approved.

## How a session flows

1. The person states the goal of the conversation in plain words.
2. The person brings the messages or context that matter, such as a post, a profile point, or an earlier thread.
3. Saybe suggests an opener grounded in that goal and that context.
4. The person edits the draft and decides whether to send it.
5. When a reply arrives, Saybe adapts the next move to what the reply changed, and the person edits and decides again.

## Why grounding matters

A suggestion built from a stated goal and supplied context has a reason to exist. It can point at the specific thing the person noticed, and it can stay aligned with what the person wants from the exchange. A suggestion built from neither is a template, and templates read as noise to the person receiving them.

The demo in this repository enforces that grounding in a simple way. A session with no goal is rejected. A session with no context point is rejected. A session on an unsupported channel is rejected. Only a session that carries all three receives a draft.

## Adapting to replies

Replies change what is possible, so the next move has to change with them. The demo models four reply kinds in a fixed way. An interested reply earns a concrete next step. A busy reply earns patience and a short later note. An unclear reply earns a plainer restatement of the goal. A declined reply earns a graceful close and no further push. Those four moves are rules in the demo and judgment in the real product, but the principle is the same in both: the reply, not the original plan, shapes the next draft.

## What the demo shows, and what it does not show

The demo shows the flow at miniature scale: 6 invented sessions, 3 openers suggested, 3 sessions rejected with reasons, 4 next moves suggested, 7 drafts created, and 0 messages sent. It does not show the Saybe product, a real model, real voice matching, or any real conversation, and it claims no usage or quality result. It is a reference implementation of the drafting flow, written in plain Python with no external packages.

## Links

1. Saybe: https://saybe-writing-agent.replit.app
2. Portfolio: https://nirmeetrao.com
3. GitHub: https://github.com/Zaczee77
4. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
