PhotoPanel is a rounded stock photo with overlaid product graphics that explain a service, with an optional animated map of dotted lines and points that tells the story of one order.

Provide `image` (a URL or imported file of a real stock photo) and `alt`, then place `OverlayCard` elements as `children`. Without `image` it shows a flat `brand-tint` placeholder so layouts can be built before photos are chosen.

- Choose a candid photo of one person in an everyday moment with calm space on one side; keep faces and hands clear of the cards.
- Use two or three `OverlayCard`s at most, staggered at different heights, each saying one result ("Refund received!", "Approval rate 94.6%").
- Add `network` when the service is about connections or routing, or to tell an order from start to end; leave it off when the photo already feels busy.
- With `network` the six points carry a name placed right after each one (never on top of it): Account takeover, Order placed, Fraud prevention, Payment, Policy protect, Dispute management. The Fraud prevention point is the live one and pulses. Change the words with `networkLabels` (up to 6, in order from start to end). Pass `networkLabels={[]}` for plain decorative dots with no text, for example behind overlay cards on a sign-in page.
- The labelled map is one image for screen readers, described as the order journey from start to end; the plain dots are hidden from them. Points stay on the left of the photo and labels sit on small raised pills, so they read on any photo: put `OverlayCard`s on the right, and with the labelled map use one or two at most.
- Overlays are always `surface-raised` with `ink` text, so they stay readable on any photo. Never put text directly on the photo.
- Motion is gentle and stops when the reader prefers reduced motion; do not add other loops.
- Use `radius-xl` corners and one PhotoPanel per section, next to the headline that explains the service.
