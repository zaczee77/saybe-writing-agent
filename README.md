# Saybe writing agent

A case study and a small runnable reference demo for Saybe, a writing agent built by Nirmeet Rao that helps a person know what to say in a conversation. Saybe is live at saybe-writing-agent.replit.app and is part of his portfolio at nirmeetrao.com. He builds AI native products across healthcare, payments, and enterprise SaaS.

## What Saybe does

You state your goal, and you bring the messages or context that matter. Saybe suggests a natural opener in your voice, then adapts the next move as replies change what is possible. It works across email, dating, and LinkedIn conversations.

One rule sits at the center of the product. Saybe never sends for you. Every word stays yours to edit and send, so the person keeps authorship of the conversation and the final say on tone, timing, and whether a message goes out at all.

## The problem

Starting a conversation is often the hardest step, and continuing one is not much easier. A reply can open a door, close one, or change the subject, and a draft written before that reply may no longer fit. Generic templates ignore the goal, ignore the context, and sound like no one in particular.

Saybe answers that problem by grounding each suggestion in two things the person supplies: a stated goal for the conversation, and the specific context that matters in it. The suggestion is a starting point for editing, not a finished message sent on autopilot.

## What the demo in this repository does

The demo folder contains a small reference demo in plain Python with no external packages and no network calls. It feeds 6 invented conversation sessions into a drafting helper. Three sessions carry a supported channel, a stated goal, and at least one context point, and each receives a suggested opener. Three sessions are rejected, one for a missing goal, one for an unknown channel, and one for missing context. The demo then suggests 4 next moves shaped by reply kind, covering interested, busy, unclear, and declined replies, and it rejects a next move for an unknown reply kind. It creates 7 drafts in total and sends 0 messages, which is the point: every draft stays in draft only status.

The docs folder holds the case study: what the product does, why the human keeps the send decision, and what the demo does and does not model.

## What this is not

This demo is not the Saybe product. It uses fixed wording rules at miniature scale, with invented sample conversations, and it calls no model. No real conversations, users, or outcomes appear here, and no usage or quality number is claimed. A real system would add the steps this demo does not model, such as model based drafting in the voice of the user and live conversation context. None of those are modeled here.

## Links

1. Saybe: https://saybe-writing-agent.replit.app
2. Portfolio: https://nirmeetrao.com
3. GitHub: https://github.com/Zaczee77
4. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
