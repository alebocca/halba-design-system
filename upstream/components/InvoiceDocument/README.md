InvoiceDocument is a preview of the halba invoice in Odoo: the A4 PDF and the email that carries it, in Italian, English and German.

It is a simulation, not a React component and not a render: the reference is the first real PDF made by Odoo with the settings in `invoice.md`. The PDF is drawn with the Light model, the light table, Open Sans (the closest font Odoo offers to DM Sans), the primary colour `brand`, the secondary `ink-muted`, the lockup on white, and the legal data in the footer as yellow placeholders because the company is not incorporated yet. The email shows the three payment states (open, partly paid, paid) and two reminders.

- Odoo owns the title, the address block, the table, the totals and the page numbers; halba sets the logo, colours, font, model and the header and footer texts.
- Hex values appear only in `invoice/odoo-settings.json` and in the email bodies, because Odoo and email clients ask for them. Everywhere else use the tokens.
- Yellow means "replace before the first invoice". Never leave a placeholder in a sent invoice.
- Change the email text in `invoice/email/gen.py` and run it again; do not edit one language by hand.
