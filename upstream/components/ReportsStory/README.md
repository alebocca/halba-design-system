ReportsStory is an animated panel with three beats: reports sent every morning, metrics split by dimension, and an AI assistant that answers and asks before moving money.

1. Three reports (`reports`) appear with their formats (`formats`) and the destination (`destination`, "Your server" by default).
2. Approval rates (`rows`: `{ psp, method, rate }`, rate from 0 to 100) fill as bars, with the dimensions as chips (`dimensions`: PSP, Method, Network, Country).
3. A question and an answer (`question`, `answer`), then a request for confirmation (`confirmText`, `confirmLabel`, `cancelLabel`) that is not confirmed by the story itself.

It sits on an `azure` panel by default.

- The assistant is generic: no logos or names of third-party products, and the buttons are drawings, not controls.
- Rates are examples. Keep up to 3 rows.
- It starts when scrolled into view, runs about 7 seconds, holds, then loops. Under reduced motion it shows all three beats at once.
