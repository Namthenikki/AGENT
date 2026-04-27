# Daily Reflection Tree — Visual Diagram

```mermaid
flowchart TD
    START([START\nGood evening...]) --> A0_OPEN

    A0_OPEN{{"A0_OPEN\nOne word — how was today?\nTough / Productive / Messy / Decent"}}
    A0_OPEN --> A0_DEC

    A0_DEC{A0_DEC\nroute}
    A0_DEC -- "Tough / Messy\n+axis1_external" --> A1_Q_HARD
    A0_DEC -- "Productive / Decent\n+axis1_internal" --> A1_Q_GOOD

    A1_Q_HARD{{"A1_Q_HARD\nWhen things went sideways,\nwhat was your first move?"}}
    A1_Q_HARD --> A1_DEC_HARD

    A1_DEC_HARD{A1_DEC_HARD\nroute}
    A1_DEC_HARD -- "found control / pushed through\n+internal" --> A1_Q2
    A1_DEC_HARD -- "waited / got stuck\n+external" --> A1_Q2

    A1_Q_GOOD{{"A1_Q_GOOD\nWhat was the main reason\nit went that way?"}}
    A1_Q_GOOD --> A1_DEC_GOOD

    A1_DEC_GOOD{A1_DEC_GOOD\nroute}
    A1_DEC_GOOD -- "planned well / mix\n+internal" --> A1_Q2
    A1_DEC_GOOD -- "luck / team\n+external" --> A1_Q2

    A1_Q2{{"A1_Q2\nHow aware were you of that\nchoice as a choice?"}}
    A1_Q2 --> A1_DEC2

    A1_DEC2{A1_DEC2\nroute}
    A1_DEC2 -- "deliberately / in hindsight\n+internal" --> A1_REF_INT
    A1_DEC2 -- "reacted / no choice\n+external" --> A1_REF_EXT

    A1_REF_INT["✦ A1_REF_INT\nYou stayed in the\ndriver's seat today."]
    A1_REF_EXT["✦ A1_REF_EXT\nThere's a version of today\nwhere you had more control."]

    A1_REF_INT --> BRIDGE_1_2
    A1_REF_EXT --> BRIDGE_1_2

    BRIDGE_1_2(["BRIDGE_1_2\nNow let's look at\nwhat you gave to it."])
    BRIDGE_1_2 --> A2_OPEN

    A2_OPEN{{"A2_OPEN\nOne real interaction — what\nenergy did you bring?"}}
    A2_OPEN --> A2_DEC_OPEN

    A2_DEC_OPEN{A2_DEC_OPEN\nroute}
    A2_DEC_OPEN -- "more than needed / expected\n+contribution" --> A2_Q_CONTRIB
    A2_DEC_OPEN -- "motions / waiting for ack\n+entitlement" --> A2_Q_ENTITLE

    A2_Q_CONTRIB{{"A2_Q_CONTRIB\nAnything today no one will\ngive you credit for?"}}
    A2_Q_CONTRIB --> A2_DEC_CONTRIB
    A2_DEC_CONTRIB{A2_DEC_CONTRIB} -- route --> A2_Q2

    A2_Q_ENTITLE{{"A2_Q_ENTITLE\nHow does the recognition\nsit with you?"}}
    A2_Q_ENTITLE --> A2_DEC_ENTITLE
    A2_DEC_ENTITLE{A2_DEC_ENTITLE} -- route --> A2_Q2

    A2_Q2{{"A2_Q2\nDid you help someone\nwithout being asked?"}}
    A2_Q2 --> A2_DEC2

    A2_DEC2{A2_DEC2\nroute}
    A2_DEC2 -- "+contribution" --> A2_REF_CONTRIB
    A2_DEC2 -- "+entitlement" --> A2_REF_ENTITLE

    A2_REF_CONTRIB["✦ A2_REF_CONTRIB\nYou gave something the\nledger won't record."]
    A2_REF_ENTITLE["✦ A2_REF_ENTITLE\nNotice where your attention\nwent today."]

    A2_REF_CONTRIB --> BRIDGE_2_3
    A2_REF_ENTITLE --> BRIDGE_2_3

    BRIDGE_2_3(["BRIDGE_2_3\nLess about what you did —\nmore about who you saw."])
    BRIDGE_2_3 --> A3_OPEN

    A3_OPEN{{"A3_OPEN\nWhose experience was in the\nframe at your hardest moment?"}}
    A3_OPEN --> A3_DEC_OPEN

    A3_DEC_OPEN{A3_DEC_OPEN\nroute}
    A3_DEC_OPEN -- "mine / mine+one\n+self" --> A3_Q_SELF
    A3_DEC_OPEN -- "whole group / someone else harder\n+altrocentric" --> A3_Q_OTHER

    A3_Q_SELF{{"A3_Q_SELF\nDid you notice someone\nelse struggling?"}}
    A3_Q_SELF --> A3_DEC_SELF
    A3_DEC_SELF{A3_DEC_SELF} -- route --> A3_Q2

    A3_Q_OTHER{{"A3_Q_OTHER\nDid that awareness change\nhow you moved through the day?"}}
    A3_Q_OTHER --> A3_DEC_OTHER
    A3_DEC_OTHER{A3_DEC_OTHER} -- route --> A3_Q2

    A3_Q2{{"A3_Q2\nAnyone who might've benefited\nfrom more of your attention?"}}
    A3_Q2 --> A3_DEC2

    A3_DEC2{A3_DEC2\nroute}
    A3_DEC2 -- "+altrocentric" --> A3_REF_OTHER
    A3_DEC2 -- "+self" --> A3_REF_SELF

    A3_REF_SELF["✦ A3_REF_SELF\nYou were inside your own\nexperience today."]
    A3_REF_OTHER["✦ A3_REF_OTHER\nYou were paying attention\nto more than just yourself."]

    A3_REF_SELF --> SUMMARY_DEC
    A3_REF_OTHER --> SUMMARY_DEC

    SUMMARY_DEC{SUMMARY_DEC\naxis1.dominant?}
    SUMMARY_DEC -- internal --> SUMMARY_STRONG
    SUMMARY_DEC -- external --> SUMMARY_GROWTH

    SUMMARY_STRONG[["SUMMARY_STRONG\nYou navigated the day rather\nthan waiting for it."]]
    SUMMARY_GROWTH[["SUMMARY_GROWTH\nIt was a day where things felt\noutside your hands."]]

    SUMMARY_STRONG --> END
    SUMMARY_GROWTH --> END

    END([END\nSee you tomorrow evening.])
```

## Node Count Summary

| Type       | Count | IDs |
|------------|-------|-----|
| start      | 1     | START |
| question   | 12    | A0_OPEN, A1_Q_HARD, A1_Q_GOOD, A1_Q2, A2_OPEN, A2_Q_CONTRIB, A2_Q_ENTITLE, A2_Q2, A3_OPEN, A3_Q_SELF, A3_Q_OTHER, A3_Q2 |
| decision   | 13    | A0_DEC, A1_DEC_HARD, A1_DEC_GOOD, A1_DEC2, A2_DEC_OPEN, A2_DEC_CONTRIB, A2_DEC_ENTITLE, A2_DEC2, A3_DEC_OPEN, A3_DEC_SELF, A3_DEC_OTHER, A3_DEC2, SUMMARY_DEC |
| reflection | 6     | A1_REF_INT, A1_REF_EXT, A2_REF_CONTRIB, A2_REF_ENTITLE, A3_REF_SELF, A3_REF_OTHER |
| bridge     | 2     | BRIDGE_1_2, BRIDGE_2_3 |
| summary    | 2     | SUMMARY_STRONG, SUMMARY_GROWTH |
| end        | 1     | END |
| **Total**  | **37**| |
