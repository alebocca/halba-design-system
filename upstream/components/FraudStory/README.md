FraudStory is an animated panel that shows the fraud verdict arriving before the PSP and deciding between an exemption and 3D Secure, with who bears a chargeback.

`payments` takes up to 3 examples `{ amount, risk, action, liability }`: `action` is "exemption" or "3ds"; `liability` is "issuer", "merchant" or "vendor" (the fraud vendor guarantee, only with an exemption). Wording can be changed with `exemptionLabel`, `threeDSLabel`, `issuerLabel`, `merchantLabel`, `vendorLabel`, `liabilityLabel`, `verdictLabel` and `pspLabel`. It sits on a `brand` panel by default.

- Pair each action with the liability your product really gives. The rule: after a successful 3D Secure the issuer bears a fraud chargeback (`"3ds"` goes with `"issuer"`); an exemption leaves it with the merchant (`"merchant"`), unless the fraud vendor covers the payment with its guarantee (`"vendor"`). So `"vendor"` goes only with `"exemption"`, never with `"3ds"`. The three defaults show the three real cases: exemption covered by the vendor, 3D Secure with the issuer, exemption borne by the merchant.
- Liability is always a word, never colour alone.
- It starts when scrolled into view, runs about 5.5 seconds, holds, then loops. Under reduced motion it shows the finished state at once.
