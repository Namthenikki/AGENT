# Sample Transcript — Persona 1: Victor
*Internal locus · Contribution · Altrocentric*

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

  → 2

[DECISION A0_DEC: answer=Productive → A1_Q_GOOD | signal: axis1_internal +1]

──────────────────────────────────────────────────────

  You said "Productive". What was the main reason it went that way?

  1.  I planned well and stayed focused
  2.  Things just lined up — could've gone either way
  3.  My team or someone else carried a lot of it
  4.  A mix of both, honestly

  → 1

[DECISION A1_DEC_GOOD: answer=I planned well → A1_Q2 | signal: axis1_internal +1]

──────────────────────────────────────────────────────

  Think back to a specific moment today where you made a call — even a
  small one. How aware were you of it as a choice?

  1.  I made it deliberately and knew why
  2.  I made it, but only realised it was a choice looking back
  3.  I reacted — I'm not sure it counted as a real decision
  4.  I don't think I had a moment like that today

  → 1

[DECISION A1_DEC2: answer=deliberately → A1_REF_INT | signal: axis1_internal +1]

──────────────────────────────────────────────────────

  ✦  You stayed in the driver's seat today — even when things felt
     uncertain. Agency doesn't mean everything goes right. It means you
     kept finding the next move instead of waiting for one to appear.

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

  → 1

[DECISION A2_DEC_OPEN: answer=more than needed → A2_Q_CONTRIB | signal: axis2_contribution +1]

──────────────────────────────────────────────────────

  Was there something you did today that no one will notice or give you
  credit for?

  1.  Yes — and I'm fine with that
  2.  Yes — and if I'm honest, part of me wanted the acknowledgment
  3.  Not really, I mostly stuck to my own lane
  4.  I don't think so

  → 1

[DECISION A2_DEC_CONTRIB: answer=fine with that → A2_Q2 | signal: axis2_contribution +1]

──────────────────────────────────────────────────────

  Did you help someone today with something that cost you real time or
  energy — without being asked?

  1.  Yes, genuinely
  2.  Technically yes, but it was partly self-interest
  3.  No — I was too stretched myself
  4.  No, and I'm slightly uncomfortable sitting with that

  → 1

[DECISION A2_DEC2: answer=Yes genuinely → A2_REF_CONTRIB | signal: axis2_contribution +1]

──────────────────────────────────────────────────────

  ✦  You gave something today the ledger won't record. That kind of
     effort is what builds the actual texture of a team — it doesn't
     show up in metrics, but it compounds invisibly over time.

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

  → 4

[DECISION A3_DEC_OPEN: answer=someone else harder → A3_Q_OTHER | signal: axis3_altrocentric +1]

──────────────────────────────────────────────────────

  You were paying attention to more than just yourself. Did that
  awareness actually change how you moved through the day?

  1.  Yes — it put my own stuff in perspective
  2.  Somewhat — I felt it but didn't let it shift my focus
  3.  Not really, I noticed but didn't act on it
  4.  It made the day harder, honestly

  → 1

[DECISION A3_DEC_OTHER: answer=perspective → A3_Q2 | signal: axis3_altrocentric +1]

──────────────────────────────────────────────────────

  If you had to name one person — anyone — who might have benefited from
  a bit more of your attention today, who comes to mind?

  1.  Someone comes to mind immediately
  2.  Maybe someone, but I'm not sure I could've given more
  3.  No one — I think I was present where it mattered
  4.  I'm drawing a blank

  → 3

[DECISION A3_DEC2: answer=present where it mattered → A3_REF_OTHER | signal: axis3_altrocentric +1]

──────────────────────────────────────────────────────

  ✦  You were paying attention to more than just yourself today. That
     kind of peripheral awareness — noticing someone else's load while
     carrying your own — is rarer than it looks. It's what makes teams
     feel like teams, not just headcounts.

     [Press Enter to continue]

[DECISION SUMMARY_DEC: axis1.dominant=internal → SUMMARY_STRONG]

══════════════════════════════════════════════════════

  Today you leaned internal on agency, contribution on orientation,
  and altrocentric on radius of concern.

  You navigated the day rather than waiting for it to be navigated for
  you. That orientation — keeping things in your own hands — is the
  foundation everything else builds on. Where you gave freely, it
  registered even if no one said so. Where your lens widened beyond
  yourself, it shaped what you actually did.

  One thing to carry into tomorrow: the moments of agency you spotted
  today — what would it look like to find one more?

══════════════════════════════════════════════════════

  [Press Enter to finish]

──────────────────────────────────────────────────────

  That's it for today. See you tomorrow evening.
```

---

**Final signals:** `axis1_internal=3, axis2_contribution=3, axis3_altrocentric=3`

**Path:** START → A0_OPEN → A0_DEC → A1_Q_GOOD → A1_DEC_GOOD → A1_Q2 → A1_DEC2 → A1_REF_INT → BRIDGE_1_2 → A2_OPEN → A2_DEC_OPEN → A2_Q_CONTRIB → A2_DEC_CONTRIB → A2_Q2 → A2_DEC2 → A2_REF_CONTRIB → BRIDGE_2_3 → A3_OPEN → A3_DEC_OPEN → A3_Q_OTHER → A3_DEC_OTHER → A3_Q2 → A3_DEC2 → A3_REF_OTHER → SUMMARY_DEC → SUMMARY_STRONG → END
