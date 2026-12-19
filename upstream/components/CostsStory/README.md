CostsStory is an animated panel that shows where the fees of one payment go and what the effective rate is.

An order (`orderLabel`, `total`) is tagged with PSP, method and channel (`context`). A bar splits the fees by line (`fees`: interchange, scheme fee, PSP markup, 3D Secure and fraud) and the effective rate counts up to the result, computed from the fees and the total. The full version adds a dispute with its evidence deadline (`dispute`) and a payout matched to a bank movement (`payout`). It sits on an `azure` panel by default.

- Amounts are in minor units (cents) and `currency` is the symbol; the rate is never typed in, so it cannot disagree with the lines.
- Up to 4 fee lines; every line has a text label and an amount, the colour only helps.
- `compact` is for the home page: order, fees and rate only.
- It starts when scrolled into view, runs about 5 seconds, holds, then loops. Under reduced motion it shows the finished state at once.
