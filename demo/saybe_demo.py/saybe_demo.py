"""Reference demo: a small conversation drafting helper.

Every sample conversation, name, and value in this file is invented.
The demo models the drafting idea behind Saybe: a person states a goal,
brings the context that matters, and receives a suggested opener that
stays theirs to edit. The demo never sends anything, and it makes no
claim about real conversations or real outcomes.
It is not the Saybe product and it calls no model and no network.
"""

CHANNELS = ["email", "dating", "linkedin"]

REPLY_KINDS = ["interested", "busy", "unclear", "declined"]


class DraftSession:
    def __init__(self, channel, goal, context_points):
        self.channel = channel
        self.goal = goal
        self.context_points = list(context_points)
        self.rejected = []
        self.drafts = []

    def validate(self):
        if self.channel not in CHANNELS:
            self.rejected.append("unknown channel")
            return False
        if not self.goal or not self.goal.strip():
            self.rejected.append("missing goal")
            return False
        if not self.context_points:
            self.rejected.append("missing context")
            return False
        return True

    def suggest_opener(self):
        if not self.validate():
            return None
        point = self.context_points[0]
        opener = (
            "Hi, I noticed "
            + point
            + ". My goal here is "
            + self.goal
            + ". Would you be open to a short exchange on that?"
        )
        draft = {"kind": "opener", "text": opener, "status": "draft only"}
        self.drafts.append(draft)
        return draft

    def suggest_next(self, reply_kind, reply_point):
        if reply_kind not in REPLY_KINDS:
            self.rejected.append("unknown reply kind")
            return None
        if reply_kind == "interested":
            text = (
                "Thanks for the reply. You mentioned "
                + reply_point
                + ". Here is one concrete next step we could take."
            )
        elif reply_kind == "busy":
            text = (
                "No rush at all. When timing is better, I can share "
                + self.context_points[0]
                + " in a short note."
            )
        elif reply_kind == "unclear":
            text = (
                "Let me say that more plainly. My goal is "
                + self.goal
                + ", and the part that matters most is "
                + reply_point
                + "."
            )
        else:
            text = "Understood, and thanks for saying so clearly. I will leave it there."
        draft = {"kind": reply_kind, "text": text, "status": "draft only"}
        self.drafts.append(draft)
        return draft


SAMPLE_SESSIONS = [
    ("email", "ask about a product role opening",
     ["your team posted about a new product role"]),
    ("linkedin", "start a conversation about AI product work",
     ["your recent post about evaluating AI products"]),
    ("dating", "suggest a first coffee meeting",
     ["your profile mention of weekend hiking"]),
    ("email", "", ["a context point with no goal"]),
    ("sms", "say hello", ["an unsupported channel example"]),
    ("email", "follow up on an introduction", []),
]


def main():
    sessions = []
    received = 0
    for channel, goal, points in SAMPLE_SESSIONS:
        received += 1
        sessions.append(DraftSession(channel, goal, points))

    openers = []
    valid_sessions = []
    for session in sessions:
        draft = session.suggest_opener()
        if draft is not None:
            openers.append(draft)
            valid_sessions.append(session)

    next_moves = []
    next_moves.append(valid_sessions[0].suggest_next("interested", "the role scope"))
    next_moves.append(valid_sessions[1].suggest_next("busy", "a busy release week"))
    next_moves.append(valid_sessions[2].suggest_next("unclear", "the meeting place"))
    declined = valid_sessions[0].suggest_next("declined", "a clear no")
    unknown = valid_sessions[0].suggest_next("angry", "an unknown kind")

    reasons = []
    for session in sessions:
        for reason in session.rejected:
            if reason not in reasons:
                reasons.append(reason)
    for session in valid_sessions:
        for reason in session.rejected:
            if reason not in reasons:
                reasons.append(reason)

    total_drafts = 0
    sent = 0
    for session in sessions:
        total_drafts += len(session.drafts)
        for draft in session.drafts:
            if draft["status"] != "draft only":
                sent += 1

    print("Sessions received: %d" % received)
    print("Openers suggested: %d" % len(openers))
    print("Next moves suggested: %d" % (len([m for m in next_moves if m]) + 1))
    print("Drafts created: %d" % total_drafts)
    print("Messages sent: %d" % sent)
    print("Rejection reasons: %s" % ", ".join(reasons))
    print("First opener: %s" % openers[0]["text"])

    assert received == 6
    assert len(openers) == 3
    assert len(valid_sessions) == 3
    assert declined is not None
    assert unknown is None
    assert total_drafts == 7
    assert sent == 0
    assert "missing goal" in reasons
    assert "unknown channel" in reasons
    assert "missing context" in reasons
    assert "unknown reply kind" in reasons
    print("All checks passed.")


if __name__ == "__main__":
    main()
