# Demo: Saybe drafting flow

A small reference demo of the drafting flow behind Saybe: a person states a goal, brings the context that matters, receives a suggested opener, and adapts the next move as replies change what is possible. Every draft stays in draft only status, and nothing is ever sent.

## How to run it

From the repository root, or from this folder:

```
python3 demo/saybe_demo.py
```

Plain Python, no external packages, no network calls.

## What it does

1. It feeds 6 invented conversation sessions into the drafting helper, covering email, LinkedIn, and dating examples, plus one session with no goal, one session on an unsupported channel, and one session with no context point.
2. It suggests openers for the 3 valid sessions, each grounded in the first context point and the stated goal of that session.
3. It rejects the other 3 sessions, one for a missing goal, one for an unknown channel, and one for missing context.
4. It suggests 4 next moves shaped by reply kind, covering interested, busy, unclear, and declined replies, and it rejects a next move asked for with an unknown reply kind.
5. It reports 7 drafts created and 0 messages sent, and all of its built in checks pass.

## What it printed when it was tested

Sessions received 6, openers suggested 3, and next moves suggested 4. Drafts created 7 and messages sent 0. Rejection reasons were missing goal, unknown channel, missing context, and unknown reply kind. All checks passed.

## What the sample data is

Every conversation, name, goal, and context point in `saybe_demo.py` is invented sample data written only to exercise the flow. Nothing here is a real conversation, a real user, or real product behaviour. A real system would add model based drafting in the voice of the user and live conversation context. None of that is modeled here, and the demo calls no model and no network.

## Files

1. `saybe_demo.py`: the demo. The channel list, the reply kinds, the sample sessions, the drafting rules, the rejection rules, and the built in assertions.
2. `README.md`: this file.
