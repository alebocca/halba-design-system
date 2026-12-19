InStoreStory is an animated panel that shows a store payment from the till to the payments list.

The till starts a payment on a terminal (`terminals`, the first is used), the halba app on the terminal shows the merchant waiting screen (`merchant`, `waitingLabel`), accepts the methods in `methods` (Card and QR by default), turns to "Approved", prints a receipt, and the store payment appears next to an online one. It sits on a `sun` panel by default.

- It is a drawing of a generic terminal, not of a device model; no third-party logos.
- `amount` and `onlineAmount` are examples; keep the fictional merchant.
- It starts when scrolled into view, runs about 6 seconds, holds, then loops. Under reduced motion it shows the finished state at once.
