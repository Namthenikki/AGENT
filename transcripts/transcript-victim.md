# Sample Transcript — Persona 2: Victim
*External locus · Entitlement · Self-centric*

---

```
──────────────────────────────────────────────────────

  Good evening. Take a breath — the day is almost done.
  Let's spend a few minutes looking back at it before you close out.

──────────────────────────────────────────────────────

  One word — how would you describe today?

  1.  Tough
  2.  Productive
  3.  Messy
  4.  Decent

  → 1

[DECISION A0_DEC: answer=Tough → A1_Q_HARD | signal: axis1_external +1]

──────────────────────────────────────────────────────

  You said "Tough". When things started going sideways, what was your
  first move?

  1.  Looked for the one thing I could actually do something about
  2.  Pushed through and hoped it would sort itself out
  3.  Waited to see what would happen
  4.  Got stuck — I couldn't really move forward

  → 3

[DECISION A1_DEC_HARD: answer=Waited → A1_Q2 | signal: axis1_external +1]

──────────────────────────────────────────────────────

  Think back to a specific moment today where you made a call — even a
  small one. How aware were you of it as a choice?

  1.  I made it deliberately and knew why
  2.  I made it, but only realised it was a choice looking back
  3.  I reacted — I'm not sure it counted as a real decision
  4.  I don't think I had a moment like that today

  → 4

[DECISION A1_DEC2: answer=no moment → A1_REF_EXT | signal: axis1_external +1]

──────────────────────────────────────────────────────

  ✦  There's probably a version of today where you had more control than
     it felt like in the moment. That's not a criticism — it's actually
     something to work with. The gap between 'things happening to me'
     and 'me navigating things' is exactly where focus matters tomorrow.

     [Press Enter to continue]

······················································

  Let's shift slightly. We've been looking at how you handled the day —
  now let's look at what you gave to it.

──────────────────────────────────────────────────────

  Think of one real interaction today — a conversation, something you
  helped with, a task you handed off. What kind of energy did you bring?

  1.  I put in more than I strictly needed to
  2.  I did what was expected — no more, no less
  3.  I was going through the motions a bit
  4.  I was waiting for some kind of acknowledgment that didn't come

  → 4

[DECISION A2_DEC_OPEN: answer=waiting for ack → A2_Q_ENTITLE | signal: axis2_entitlement +1]

──────────────────────────────────────────────────────

  When you think about the recognition you got (or didn't get) today,
  how does it sit with you?

  1.  I got fair credit for what I put in
  2.  I worked hard and it mostly went unnoticed
  3.  I'm not sure the effort-to-recognition ratio was balanced
  4.  I didn't really think about it

  → 2

[DECISION A2_DEC_ENTITLE: answer=went unnoticed → A2_Q2 | signal: axis2_entitlement +1]

──────────────────────────────────────────────────────

  Did you help someone today with something that cost you real time or
  energy — without being asked?

  1.  Yes, genuinely
  2.  Technically yes, but it was partly self-interest
  3.  No — I was too stretched myself
  4.  No, and I'm slightly uncomfortable sitting with that

  → 3

[DECISION A2_DEC2: answer=too stretched → A2_REF_ENTITLE | signal: axis2_entitlement +1]

──────────────────────────────────────────────────────

  ✦  It's worth noticing where the attention went today — toward what
     you received versus what you gave. That pull is completely normal.
     The fact that you're looking at it right now is actually the thing
     that matters.

     [Press Enter to continue]

······················································

  One last thing. This one's less about what you did today, and more
  about who you actually saw.

──────────────────────────────────────────────────────

  Think about the most emotionally heavy moment of your day. Whose
  experience was in the frame when it happened?

  1.  Mostly mine — I was the one carrying it
  2.  Mine and one other person's
  3.  The whole group or team affected
  4.  Honestly, someone else had it harder — that's what stayed with me

  → 1

[DECISION A3_DEC_OPEN: answer=mostly mine → A3_Q_SELF | signal: axis3_self +1]

──────────────────────────────────────────────────────

  That's fair — when you're carrying something, it's hard to widen the
  lens. Was there a moment today where you noticed someone else
  struggling, even briefly?

  1.  Yes, and I checked in with them
  2.  Yes, but I was too caught up to do anything about it
  3.  Not really — I was pretty deep in my own head
  4.  I don't think I picked up on it

  → 3

[DECISION A3_DEC_SELF: answer=own head → A3_Q2 | signal: axis3_self +1]

──────────────────────────────────────────────────────

  If you had to name one person — anyone — who might have benefited from
  a bit more of your attention today, who comes to mind?

  1.  Someone comes to mind immediately
  2.  Maybe someone, but I'm not sure I could've given more
  3.  No one — I think I was present where it mattered
  4.  I'm drawing a blank

  → 4

[DECISION A3_DEC2: answer=blank → A3_REF_SELF | signal: axis3_self +1]

──────────────────────────────────────────────────────

  ✦  You were inside your own experience today. That's not a failure —
     it's honest. The question for tomorrow is a small one: is there
     one person whose day you might touch differently if you were
     looking just slightly outward?

     [Press Enter to continue]

[DECISION SUMMARY_DEC: axis1.dominant=external → SUMMARY_GROWTH]

══════════════════════════════════════════════════════

  Today you leaned external on agency, entitlement on orientation,
  and self-centric on radius of concern.

  It was a day where things felt outside your hands more than inside
  them. That happens — and recognising it is genuinely more useful than
  pretending otherwise. The practice isn't about forcing positivity. It's
  about getting slightly better at spotting the next available move,
  however small.

  One thing to carry into tomorrow: somewhere in today, you did make a
  call. What was it, and what would you do with it differently?

══════════════════════════════════════════════════════

  [Press Enter to finish]

──────────────────────────────────────────────────────

  That's it for today. See you tomorrow evening.
```

---

**Final signals:** `axis1_external=3, axis2_entitlement=3, axis3_self=3`

**Path:** START → A0_OPEN → A0_DEC → A1_Q_HARD → A1_DEC_HARD → A1_Q2 → A1_DEC2 → A1_REF_EXT → BRIDGE_1_2 → A2_OPEN → A2_DEC_OPEN → A2_Q_ENTITLE → A2_DEC_ENTITLE → A2_Q2 → A2_DEC2 → A2_REF_ENTITLE → BRIDGE_2_3 → A3_OPEN → A3_DEC_OPEN → A3_Q_SELF → A3_DEC_SELF → A3_Q2 → A3_DEC2 → A3_REF_SELF → SUMMARY_DEC → SUMMARY_GROWTH → END

---

**Note:** The two paths share no nodes after A0_DEC. Every question, decision, reflection, and summary is different — the tree genuinely branched. The summary for this persona names the axes differently and ends with a different closing prompt, pointing toward agency rather than continuation.
