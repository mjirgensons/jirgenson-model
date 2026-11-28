# Content rules by area (profile "content"; checked in VC7 and VC10)

These rules switch on when the production profile names the area. `python core/scripts/checks.py content <script file>` checks a script against them; its phrase lists are in English, so a script in another language is checked by you against the same rules, and the compliance list says so. A finding is fixed before the forecast; the owner sees any that stay.

## finance (money, investing, saving, debt)
- No promise of returns, profit or safety: no "guaranteed", "risk-free", "you will make", "get rich", "double your money".
- Say plainly in the video and in the description that it is not financial or investment advice.
- A number about returns, rates or prices comes from a named source with a date; otherwise it is marked [verify].

## health (medicine, therapy, fitness, nutrition)
- No diagnosis and no promise of treatment: no "cures", "will heal", "guaranteed to", "100% effective", "instead of seeing a doctor", "diagnose yourself".
- Say that it is not medical advice and that the viewer should see a professional.
- A health claim comes from the owner as a professional, or from a named source; otherwise it is marked [verify].

## children (made for kids)
- The video is set as made for kids on the platform. Then comments, notifications, cards and end screens, save to playlist and autoplay on home are not available (YouTube Help 9632097, checked 2026-11-28).
- So the script has no call to comment, subscribe or ring the bell, no "link in the description", and never asks a child for a name, a place, a photo or anything personal.
- Gate 5 is read without comments; gate 6 is read from views from playlists and returning viewers, not from end screens (core/scripts/gates.py).

## Every channel
- Synthetic voice or realistic generated pictures: remind the owner once to check the platform's disclosure setting (prompt S8).
- Music only with a licence the owner can show; the credit line goes into the description.
