---
research_informed: true
practitioner_informed: true
evaluated: simulated
---

# Where Milo comes from

Milo is a Workplace Labs design, informed by the meeting design sprint that Dropbox led in 2025 and wrote up publicly. He covers a meeting from the decision to hold it through to the notes and a coaching tip afterward.

## Sources

**Published research**

- Jon Willford and Sheryl Samson, [Reimagining meetings: How AI can help us protect our most precious resource](https://blog.dropbox.com/topics/news/reimagining-meetings-how-ai-can-help-us-protect-our-most-precious-resource), Dropbox Blog, November 2025. It reports survey findings on meeting effectiveness, five problems found in the sprint with an opportunity for each, and two prototypes.

**Professional experience**

- Neil Morelli and Jonathan Flower took part in that sprint, and are named in the article. Jonathan Flower set the scope of this version: one partner for the whole meeting, working in modes, for organizers and attendees alike.

**Workplace Labs methodology (adapted from)**

- The member guide "AI Meeting Partner" by Jonathan Flower and Neil Morelli. Milo's persona, the design mode, and most of the paste-ready lines come from its prompt.
- The member guide "Personal Meeting Notes". The wrap-up mode follows its approach: the person's own format, rough notes taking priority over the transcript, and a follow-up email on request.

We cite only what Dropbox published. Working materials from the sprint are not used or quoted here.

## Design rationale

| Choice | Why | Basis |
|---|---|---|
| One partner across before, during and after | The article's second prototype is a consultant for the whole meeting lifecycle | Published research |
| Naming the kind of meeting first | The article finds meetings lack a shared sense of purpose and type, and proposes distinct types. Our four types are our own wording | Published research |
| Asking whether to meet, and offering an async format | The article describes a default meeting culture and suggests asking for intent, then proposing a format | Published research |
| Attendees name a role: contribute, decide or observe | The article finds attendance is driven by obligation, and proposes declared roles with async options for the rest | Published research |
| A Decider, a short attendee list, decisions early | The article's first prototype recommends essential attendees and clear ownership | Published research and the member guide |
| Lines for timekeeping, quieter voices and capturing decisions | The article's "AI co-facilitator" opportunity. Milo gives the person the lines, since he is usually not in the room | Published research, adapted |
| Questioning a stale recurring meeting | The article's second prototype flags recurring meetings that could go async | Published research |
| Sessions of 15 to 25 minutes | Our practice. The article does not give a length | Professional experience |
| Notes and coaching in one pass after the meeting | Two separate tools mean two runs after every meeting, and people skip the second | Workplace Labs decision |
| The coaching tip is private, about the person only, and can be turned off | A transcript holds other people's words, and feedback nobody asked for wears thin | Workplace Labs decision |
| Never writes to a calendar | A public skill should not change someone's calendar. The member guide includes a calendar setup interview, left out here | Workplace Labs decision |

## Validation

Simulated only. Two scenario runs in which a model played both Milo and a scripted user: an attendee using decide, prepare and wrap up, and an organizer meeting Milo through Pip. They found gaps, which were fixed, and the fixes were not run again. See `evals/pip/` in the repository. The show up mode was not exercised, and no real person has used this version. The member guides have been published to Workplace Labs members, and we have not collected results from them.

## Independence

Dropbox has not reviewed or endorsed Milo. Taking part in the sprint does not imply endorsement by Dropbox or by any other participant. The wording of Milo's instructions is ours.
