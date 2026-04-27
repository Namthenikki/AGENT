# Design Rationale — Daily Reflection Tree

## How I Approached It

The first thing I did before building anything was sit down at 11pm and try to actually answer the questions I was drafting. That sounds obvious, but it changed a lot. My early prototypes had questions like "Did you take ownership of your work today?" — and reading them back, I realised I'd click through them without thinking. When the "right" answer is visible in the question itself, the tool stops working.

So the constraint I kept coming back to was: **every option has to be genuinely choosable**. Not just defensible — actually honest. That's harder than it sounds because the psychology we're dealing with (locus of control, entitlement, self-transcendence) is stuff people are already slightly defensive about. The questions have to make them stop and think, not reassure them they're already fine.

---

## Axis 1: Locus of Control

Rotter's original scale (1954) is a forced-choice format — you pick between two statements, and neither option is dressed up to look better. I tried to carry that into the questions here. The hard day / good day split at the start matters because the same underlying agency question lands differently depending on context. Asking someone on a bad day "what made it happen?" is strange. Asking "what was your first move?" is honest.

The second Axis 1 question — how aware were you of that choice *as a choice* — came from Dweck's work on growth mindset, specifically the idea that the shift isn't between effort and no effort. It's between *noticing* you had a choice and not noticing. Most fixed-mindset behaviour isn't conscious. The question tries to surface that, without making anyone feel accused of anything.

**Trade-off I made here:** I could've kept the hard-day and good-day paths completely separate through Axis 1, with different Q2s for each. I collapsed them into a shared Q2 because the thing I actually wanted to surface (awareness of agency) doesn't depend on how the day started. Cleaner, less redundant, and it focuses the question better.

---

## Axis 2: Orientation

This was the hardest axis to write without moralizing. Campbell et al.'s 2004 work on psychological entitlement frames it as a relatively stable trait, but I didn't want the tree to land that way. One bad day where you wanted recognition doesn't make someone entitled — and a reflection tool that makes people feel judged is just going to get avoided.

The question I'm most satisfied with is "Was there something you did today that no one will notice or give you credit for?" It's genuinely two-directional: some people will answer yes and feel good; others will answer yes and realise they actually wanted the acknowledgment. That ambivalence is exactly what Organ's OCB research (1988) is pointing at — the difference between genuinely discretionary effort and effort that's transactional but framed as generous.

The recognition question in the entitlement branch ("how does it sit with you?") is a softer version of what I originally drafted, which was "do you feel you deserved more?" — that was a bit much. Still honest, just less confrontational.

**Trade-off:** The Axis 2 branching converges to a shared Q2 quicker than I'd like. Ideally I'd have a different second question depending on whether someone came from the contribution or entitlement path — the follow-up that makes sense for someone who said "I put in more than needed" is genuinely different from someone who said "I was waiting for acknowledgment." I didn't have time to build that out cleanly.

---

## Axis 3: Radius of Concern

Maslow's self-transcendence (1969) is the least-read part of his work — it doesn't appear in most psychology summaries, and even Maslow only wrote about it seriously toward the end of his career. The core claim is that the healthiest human orientation isn't self-actualization but concern for something larger than yourself. I found Batson's work on perspective-taking (2011) more useful operationally — he distinguishes between imagining someone else's experience and feeling distress on their behalf. The tree aims for the former.

The opening question for this axis — "whose experience was in the frame?" — is the one I rewrote most. Early versions asked "did you think about others today?" which is too easy to say yes to. The frame metaphor is more accurate: it's not whether you *thought* about someone else, it's whether they were actually in the picture when you were experiencing the moment.

The last question of the axis ("I'm slightly uncomfortable sitting with that" as an option) was deliberate. The tree needs at least one moment where honesty costs something. Otherwise it's just a wellness checklist.

---

## What I'd Fix With More Time

The summary nodes are the weakest part of what I built. They interpolate the dominant signals correctly, but the text reads a bit broadly — true enough to apply to anyone in that quadrant rather than to this specific person on this specific day. What I'd actually want is interpolation of specific answers, not just axis dominants. If someone answered "I reacted" on the Axis 1 Q2, the summary should say that back to them. The JSON structure supports this; I just didn't have time to write enough summary variants to do it justice.

I'd also add a short closing question at the end asking for one concrete thing to carry into tomorrow. The session currently ends with observation, which is fine, but forward motion would make it more useful as a daily habit rather than a one-off.

The Axis 2/3 branching is also less differentiated than Axis 1 — some paths converge earlier than they should. The psychological resolution of each axis would be sharper if the follow-up questions diverged based on the first signal rather than converging to a shared Q2.

---

*Written after about 6 hours on the tree design and 3 hours on the agent. The agent is Python, no dependencies beyond stdlib, runs from CLI.*
