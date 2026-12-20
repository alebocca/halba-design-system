# The halba invoice in Odoo

How halba invoices look and read: the **PDF** that Odoo makes and the **email** that carries it. Everything here works with what Odoo gives the free plan: no Studio, no modules, no custom QWeb template, no code. The fiscal document is the FatturaPA XML that Odoo sends to the SdI; the PDF is a courtesy copy for the customer, so it has to be clear and calm, not clever.

Preview: group **Invoice**, `InvoiceDocument` (a simulation of the PDF and of the email in Italian, English and German). Files: `invoice/odoo-settings.json` (the values to type), `invoice/odoo/` (the three HTML snippets), `invoice/email/` (the email bodies, `gen.py` makes them), `brand/halba-invoice-logo.png`. **The preview is not a render.** The reference is the first real PDF made by Odoo with these settings (section 8).

## 1. What Odoo allows, and what it does not

The PDF is made by wkhtmltopdf from an Odoo template that halba cannot edit. The only handles are in **Settings, Companies, Configure Document Layout**:

| Handle | Values |
| --- | --- |
| Logo | An image |
| Document model | Light, Bubble, Wave, Folder, Center, Dual, Lines, Compact |
| Table design | light, boxed, bold, striped, bubble, column, compact |
| Font | Lato, Roboto, Open Sans, Montserrat, Oswald, Raleway, Tajawal, Noto Sans Mono |
| Colours | A primary and a secondary, in hex (custom colours on) |
| Texts (HTML) | Company tagline (in the header), footer, company details |
| Payment QR code | Yes or no |
| Paper | A4, margins 52 mm top and 32 mm bottom, 90 dpi: fixed |

**Odoo owns:** the invoice title and number, where the customer address goes, the dates and references, the line table and its columns, the totals and the tax summary, the payment communication, the QR code, the page numbers and any "Powered by" mark of the plan. **halba owns:** logo, colours, font, model, table design, and the three HTML texts. The email body is the other thing halba owns: Odoo adds the attachment and puts the body inside its notification layout.

Consequences: no DM Sans or Plus Jakarta Sans in the PDF, no dark mode, no illustrations, no custom columns. Inline styles only in the HTML fields; anything else is stripped or ignored by wkhtmltopdf. Do not use flexbox, grids, web fonts or images in those fields.

## 2. Choices

The settings below come from what Odoo documents for each model and from measurements; I could not see Odoo's own render. Section 8 is the check to run on the first real PDF, and each choice names its fallback.

**Model: Light; table design: light.** The invoice is a document, not a page of the product: no shapes, no bands, no colour fills, nothing that wkhtmltopdf can render badly. As far as I know Light keeps the logo and the company data on one band and lets the numbers carry the page. The light table draws a thin line under the header in the primary colour and hairlines between rows, which suits invoices with three or four lines (a fee, a usage line, a discount). If the first real PDF looks too plain, the next step is **Lines**; if lines wrap onto a second page, **Compact**. Do not choose Bubble, Wave or Folder: the decoration is built from images and it does not survive printing in black and white, which is how accountants print.

**Font: Open Sans.** DM Sans, the font of the product, is not offered. I measured the eight candidates against it at the same size on typical invoice text (descriptions, amounts, "Transazioni oltre le incluse"):

| Font | Width of text vs DM Sans | Width of figures | x-height / cap height (DM Sans 0.73) | Note |
| --- | --- | --- | --- | --- |
| **Open Sans** | **+1.0%** | **-0.2%** | 0.75 | Same width and the same tall lowercase; open, calm shapes |
| Raleway | -0.4% | -1.6% | 0.75 | Old-style figures (digits of uneven height): bad for amounts |
| Roboto | -3.6% | -2.7% | 0.74 | Neutral, a little narrower and colder |
| Lato (today) | -5.5% | -0.3% | 0.71 | Smaller lowercase, reads small at 9 pt |
| Montserrat | +6.8% | +2.4% | 0.76 | The closest shapes (geometric, round) but wide: descriptions wrap and columns squeeze |

Open Sans is the closest in size and rhythm, so the invoice has the same texture and the table does not wrap more than the product's own screens. It is a humanist sans, not a geometric one, so the round letters are less round than DM Sans: this is the price of the choice. Oswald, Tajawal and Noto Sans Mono are too condensed, a different script or monospaced. Plus Jakarta Sans is only the logo, and the logo is an image.

**Colours.** Primary `brand` `#5b47e0`, secondary `ink-muted` `#5c5c66`. Odoo uses the primary for the title and accents, and the secondary for labels and rules; which element takes which colour depends on the model, so the pairs below are the worst cases.

| Pair | Contrast |
| --- | --- |
| `#5b47e0` on white (title, table header text) | 6.1 : 1 |
| White on `#5b47e0` (if a layout fills with it) | 6.1 : 1 |
| `#5c5c66` on white (labels, footer) | 6.6 : 1 |
| White on `#5c5c66` (if a layout fills with it) | 6.6 : 1 |
| `ink` `#0e0e10` on white (all body text, set by Odoo) | 19.3 : 1 |

Everything passes 4.5 : 1, also when the PDF is printed in grey. The secondary is a grey, not `ink`, so a fill or a rule never reads as black; the text stays black either way. A tint (`brand-tint`) is not used: 4.1 : 1 with `brand` text on it.

**Logo.** `brand/halba-invoice-logo.png`: the lockup (mark and `halba`, lowercase) on an opaque white background, PNG RGB, **1374 x 480 px** (about 30 KB), made for 300 dpi: Odoo scales it down to the height its model gives the logo (about 1.5 cm in the Light model: to check on the first PDF), so it stays sharp on paper and when zoomed. White background on purpose: an opaque image cannot go grey or black where a model does not handle transparency. The name is always `halba`, never `Halba` or `HALBA`.

**Tagline field: `halba.ai`**, in primary and bold. There is no approved tagline, and a slogan on an invoice is noise, so the field holds the website. Replace it only with a line the brand has approved.

**Payment QR code: off until the IBAN is entered on the company bank account, then on.** Odoo builds the code from that account; with a placeholder it would draw a code that pays nowhere. Italian customers pay by bank transfer, so the code is useful once it works.

## 3. The page, from top to bottom

1. **Header** (in the 52 mm margin): logo on the left; company details on the right (name in bold, address, VAT number) and the tagline.
2. **Customer**: name and address, at the right (Odoo's place).
3. **Title**: "Fattura INV/2026/00001", the biggest thing on the page, in the primary colour.
4. **Dates and reference**: invoice date, due date and the reference, which for halba is the **statement number** (EC2026-00001).
5. **Lines**: description, quantity, unit price, tax, amount. Descriptions are written by the back office: "Canone mensile", "Transazioni oltre le incluse" (quantity × price), discounts as negative lines.
6. **Totals**: taxable amount, VAT 22% for Italian customers, **Total** in bold, the second biggest thing.
7. **Statement note and payment communication**: "Estratto conto EC…, periodo dal … al …", then the number to quote in the transfer.
8. **Footer** (in the 32 mm margin): the legal data of the company in one centred block, small, muted, then Odoo's page number.

The title and the total are the two things that must be found in a second. Everything else is quiet.

## 4. Settings card

Type these in **Configure Document Layout** (the same values are in `invoice/odoo-settings.json`):

| Field | Value |
| --- | --- |
| Document model | Light |
| Table design | light |
| Font | Open Sans |
| Primary colour | `#5b47e0` |
| Secondary colour | `#5c5c66` |
| Logo | `brand/halba-invoice-logo.png` (1374 x 480 px) |
| Company tagline | `invoice/odoo/slogan.html` |
| Footer | `invoice/odoo/footer.html` |
| Company details | `invoice/odoo/company-details.html` |
| Payment QR code | No for now; Yes once the IBAN is entered |
| Paper | A4, 52 mm top, 32 mm bottom, 90 dpi (do not change) |

HTML snippets, with inline styles only. A **yellow** span is a placeholder: the company is not incorporated yet, so each datum is written as `[…]` on a yellow ground that cannot be missed on a printed page. Replace the whole span, yellow included.

Tagline:

```html
<span style="font-weight:700;color:#5b47e0;">halba.ai</span>
```

Company details:

```html
<strong><span style="background-color:#ffe98a;color:#0e0e10;">[Ragione sociale]</span></strong><br/><span style="background-color:#ffe98a;color:#0e0e10;">[Via e numero]</span>, <span style="background-color:#ffe98a;color:#0e0e10;">[CAP]</span> <span style="background-color:#ffe98a;color:#0e0e10;">[Città]</span> (<span style="background-color:#ffe98a;color:#0e0e10;">[PR]</span>)<br/>P. IVA <span style="background-color:#ffe98a;color:#0e0e10;">[partita IVA]</span>
```

Footer (the compulsory data of an Italian company: name, registered office, VAT number, REA, share capital, PEC, IBAN):

```html
<div style="text-align:center;font-size:8pt;line-height:1.5;color:#5c5c66;"><span style="background-color:#ffe98a;color:#0e0e10;">[RAGIONE SOCIALE]</span> · Sede legale <span style="background-color:#ffe98a;color:#0e0e10;">[via, CAP, città, provincia]</span> · P. IVA <span style="background-color:#ffe98a;color:#0e0e10;">[partita IVA]</span> · REA <span style="background-color:#ffe98a;color:#0e0e10;">[provincia-numero]</span> · Capitale sociale € <span style="background-color:#ffe98a;color:#0e0e10;">[importo]</span> i.v.<br/>PEC <span style="background-color:#ffe98a;color:#0e0e10;">[PEC]</span> · IBAN <span style="background-color:#ffe98a;color:#0e0e10;">[IBAN]</span> · halba.ai</div>
```

The footer is 8 pt on purpose: it is a legal line, not content, and 8 pt on A4 is still legible. Do not go lower. `ink` on the yellow is 15.9 : 1.

If the company is a single-member company or is in liquidation, the law asks for it in the footer: add it after the share capital when it applies.

## 5. The email

Odoo sends the invoice with the template **Fattura: invio** (`account.move`). Odoo attaches the PDF and puts the body inside its own notification layout (its header and footer stay: they are not ours). So the body is designed alone, on white, and must work when images are off.

Principles are those of `email.md`: one message, short, nothing to click, works without images, light theme only, Plus Jakarta Sans stack ending in system fonts, tables and inline styles only, no web fonts. Differences from the account emails: no logo (Odoo's layout shows the company), no button (there is nothing to do but pay, and the way to pay is in the PDF), no dark mode (Odoo's layout is white and the body must not fight it).

**Anatomy:**

1. Eyebrow "Fattura" (DM Mono stack, uppercase, brand), as in `email.md`.
2. Headline: "Fattura INV/2026/00001" (28/34, 700).
3. One sentence: for whom, and that the PDF is attached as a courtesy copy.
4. A small table: number, statement number (if any), amount, due date (if any), status.
5. One sentence that says what to do: nothing (paid), pay the rest (partly paid), pay by the due date (open).
6. Who to write to (a placeholder until there is a billing mailbox).
7. A hairline and the company line (name, registered office, VAT number) in placeholders.

The status is one of three, from `object.payment_state`: **paid** (`paid`, `in_payment`), **partly paid** (`partial`: says how much is left) and **open** (everything else). The email never says "overdue": it does not know when it is sent.

**Languages.** One body per language, in `invoice/email/it`, `en`, `de`. Odoo keeps a translation per language of the body: open the template, switch the language with the globe icon next to the body, paste. The language used for each customer is the customer's language in Odoo. Italian uses "tu", German "du", no "Dear".

**Variables used.** From the brief: `object.partner_id.name`, `object.name`, `object.ref`, `object.invoice_date_due`, `format_amount(object.amount_total, object.currency_id)`, `object.payment_state`, `object.company_id.name`. The subject is `{{ object.name }}` inside the sentence ("Fattura {{ object.name }} da halba").

**To verify in Odoo** (not in the brief; standard in Odoo, but check them in the real template before relying on them):

| Expression | Used for | If it fails |
| --- | --- | --- |
| `format_date(object.invoice_date_due)` | The due date in the person's format | Use `object.invoice_date_due` (prints 2027-01-31) |
| `format_amount(object.amount_residual, object.currency_id)` | The amount left to pay when partly paid | Remove the partly-paid sentence and say "the rest" |
| `object.payment_state` values `paid`, `in_payment`, `partial` | The three statuses | Check the values on a paid and a partly paid invoice |

**Reminders.** "Gentile promemoria", "Secondo promemoria" and "Ultimo promemoria" use the same anatomy and the same variables; the amount that matters is the amount left. The tone goes from calm to direct, never to a threat, and the last one asks the person to write if there is a problem. Files: `reminder-1`, `reminder-2`, `reminder-3` in each language, and their subjects in `invoice/email/templates.json`.

**Copy limits.** The email does not say whether a late fee or an action will follow, and does not give payment details (they are in the PDF, made by Odoo). Do not add any of that without the accountant's text.

## 6. What stays Odoo and what does not

| Stays Odoo | Is halba |
| --- | --- |
| Invoice number, dates, reference, taxes, totals | Logo, colours, font, model, table design |
| Address block, table columns, page numbers | Header and footer texts, the legal line |
| The notification layout around the email | The body of the email, in three languages |
| The XML to the SdI (the fiscal document) | Nothing: halba does not touch it |

## 7. Placeholders and open points

- **The company is not incorporated.** Name, registered office, VAT number, REA, share capital, PEC, IBAN: all `[…]` on yellow in the PDF and in the email, and in the footer of the preview. Each must be replaced before the first invoice is sent: search the PDF for yellow.
- **Billing mailbox** for "Domande sulla fattura": `[email di fatturazione]`. It can become `object.company_id.email`, if the company email is the billing one.
- **Tagline**: the field holds `halba.ai` until a tagline is approved.
- **Non-Italian customers**: the email calls the PDF "a courtesy copy" for everyone. Whether that is right for customers abroad, who may need the PDF as the invoice itself, is a question for the accountant.
- **The "Powered by Odoo" mark and Odoo's email footer** come with the plan; halba cannot remove them.
- **Email fonts** stay on Plus Jakarta Sans, like the other emails; `email.md` is not changed by this work.

## 8. Check against the first real PDF

When Odoo has made the first PDF with these settings, compare it to the preview and fix the settings, not the preview:

1. The title and the total are the largest things; the table does not wrap; four lines fit one page, and a long statement goes to a second page without cutting a row.
2. The logo is sharp and not more than about 1.5 cm tall; the company details do not overlap the logo.
3. Everything in the primary colour is readable; print it in grey and check the table header.
4. The footer is complete on one or two lines, readable at 8 pt, with no yellow left once the data exists.
5. Send the email to yourself in each language, with a paid, a partly paid and an open invoice; check that the date and the amount are in the right format, and that the PDF is attached.
6. Check the verify-in-Odoo variables (section 5).

## 9. Files

```
invoice.md                         this guide
invoice/odoo-settings.json         the values to type in Configure Document Layout
invoice/odoo/                      slogan.html, company-details.html, footer.html
invoice/email/                     it/ en/ de/: invoice-send.html and reminder-1..3.html
invoice/email/templates.json       subjects, variables, what to verify
invoice/email/gen.py               makes the bodies (one source): change a sentence or a colour there and run it again
brand/halba-invoice-logo.png       the lockup on white, 1374 x 480 px
components/InvoiceDocument/        the preview (simulation of PDF and email)
```
