SavedCardsStory is an animated panel that shows a card saved once, with 3D Secure and no payment, then charged again on different PSPs.

It runs in four beats: the card is saved (`cardLabel`, `saveNote`, `threeDS`), the token appears (`token`), the agreement is shown (`agreement`), then each later charge appears with its PSP and the line "Agreement checked". The full version adds the use cases as chips (`uses`) and a closing note that every charge carries the references of the first payment (`linkedLabel`). It sits on a `brand` panel by default.

- `charges` takes up to 3 `{ psp, label, amount }`; each one is on a different PSP. Names and amounts are examples: keep the fictional merchant (Northwind).
- `compact` is for the home page: no use cases, no closing note, two charges.
- Show a token as `pm_…`, never a real one, and a masked card number only.
- Props are plain strings and arrays, so it works as an Astro island (`client:visible`).
- It starts when scrolled into view, runs about 6.5 seconds, holds, then loops. Under reduced motion it shows the finished state at once. The panel is one image with a text description of the whole sequence.
