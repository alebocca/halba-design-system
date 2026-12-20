#!/usr/bin/env python3
"""Generates the Odoo "Fattura: invio" email bodies and the three payment reminders (it, en, de)
as QWeb HTML for Odoo, and a rendered sample for the preview card. One source: change a sentence or a
colour here and run again, never edit a language by hand.  usage: python3 gen.py <out-dir>"""
import json, os, sys, html

INK, MUTED, BORDER, SUNKEN, BRAND, SUN = '#0e0e10', '#5c5c66', '#deded8', '#efefeb', '#5b47e0', '#ffe98a'
SANS = "'Plus Jakarta Sans',-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif"
MONO = "'DM Mono',ui-monospace,Menlo,Consolas,monospace"

# Variables read from Odoo. VERIFY lists the ones the brief did not name: check them in the real mail template.
VARS = {
  'partner': ('object.partner_id.name', 'Northwind S.r.l.'),
  'name': ('object.name', 'INV/2026/00001'),
  'ref': ('object.ref', 'EC2026-00001'),
  'total': ('format_amount(object.amount_total, object.currency_id)', None),
  'residual': ('format_amount(object.amount_residual, object.currency_id)', None),
  'due': ('format_date(object.invoice_date_due)', None),
  'company': ('object.company_id.name', 'halba'),
}
VERIFY = ['format_date(object.invoice_date_due)', 'format_amount(object.amount_residual, object.currency_id)', "object.payment_state == 'partial' / 'paid' / 'in_payment'"]

def ph(text):  # placeholder that cannot be missed
    return f'<span style="background-color:{SUN};color:{INK};">[{text}]</span>'

L = {
 'it': dict(lang='it', eyebrow='Fattura', due_h='Scadenza', n='Numero', r='Estratto conto', t='Importo', rem='Da pagare', st='Stato',
   s_paid='Pagata', s_part='Pagata in parte', s_open='Da pagare',
   lead='Ecco la fattura per {partner}, con il PDF allegato a questa email come copia di cortesia.',
   m_paid='Non devi fare nulla: la fattura risulta pagata. Grazie.',
   m_part='Hai già pagato una parte. Restano {residual} da saldare entro il {due}.',
   m_open_due='Ti chiediamo di pagarla entro il {due}. Le istruzioni di pagamento sono nel PDF allegato.',
   m_open='Ti chiediamo di pagarla. Le istruzioni di pagamento sono nel PDF allegato.',
   contact='Domande sulla fattura? Scrivi a {mail}.', mail='email di fatturazione',
   foot='{company} · {legal} · {address} · P. IVA {vat}', legal='ragione sociale', address='sede legale', vat='partita IVA',
   subj='Fattura {{ object.name }} da halba', title='Fattura {name}',
   rem_t=['Promemoria: fattura {name}', 'Secondo promemoria: fattura {name}', 'Ultimo promemoria: fattura {name}'],
   rem_lead=['La fattura {name} di {total} per {partner} non risulta ancora pagata. Se hai già pagato, ignora questa email e grazie.',
             'Ti abbiamo già scritto per la fattura {name} di {total} e non risulta ancora pagata. Se hai già pagato, ignora questa email e grazie.',
             'Questo è l’ultimo promemoria per la fattura {name} di {total}, che non risulta ancora pagata. Se c’è un problema, scrivici subito e troviamo una soluzione.'],
   rem_subj=['Promemoria: fattura {{ object.name }}', 'Secondo promemoria: fattura {{ object.name }}', 'Ultimo promemoria: fattura {{ object.name }}'],
   rem_msg='Ti chiediamo di pagare {residual}{by}. Le istruzioni di pagamento sono nel PDF allegato.', by=' entro il {due}', sample_total='272,55 €', sample_resid='172,55 €', sample_due='31 gen 2027'),
 'en': dict(lang='en', eyebrow='Invoice', due_h='Due date', n='Number', r='Statement', t='Amount', rem='Left to pay', st='Status',
   s_paid='Paid', s_part='Partly paid', s_open='To pay',
   lead='Here is the invoice for {partner}, with the PDF attached to this email as a courtesy copy.',
   m_paid='There is nothing to do: the invoice is paid. Thank you.',
   m_part='You have already paid part of it. {residual} is left to pay by {due}.',
   m_open_due='Please pay it by {due}. The payment details are in the attached PDF.',
   m_open='Please pay it. The payment details are in the attached PDF.',
   contact='Questions about the invoice? Write to {mail}.', mail='billing email',
   foot='{company} · {legal} · {address} · VAT {vat}', legal='company name', address='registered office', vat='VAT number',
   subj='Invoice {{ object.name }} from halba', title='Invoice {name}',
   rem_t=['Reminder: invoice {name}', 'Second reminder: invoice {name}', 'Last reminder: invoice {name}'],
   rem_lead=['Invoice {name} for {total} for {partner} is not paid yet. If you have already paid, please ignore this email, and thank you.',
             'We wrote to you about invoice {name} for {total} and it is still not paid. If you have already paid, please ignore this email, and thank you.',
             'This is the last reminder for invoice {name} for {total}, which is still not paid. If there is a problem, write to us now and we will find a solution.'],
   rem_subj=['Reminder: invoice {{ object.name }}', 'Second reminder: invoice {{ object.name }}', 'Last reminder: invoice {{ object.name }}'],
   rem_msg='Please pay {residual}{by}. The payment details are in the attached PDF.', by=' by {due}', sample_total='€272.55', sample_resid='€172.55', sample_due='Jan 31, 2027'),
 'de': dict(lang='de', eyebrow='Rechnung', due_h='Fällig am', n='Nummer', r='Abrechnung', t='Betrag', rem='Offen', st='Status',
   s_paid='Bezahlt', s_part='Teilweise bezahlt', s_open='Zu zahlen',
   lead='Hier ist die Rechnung für {partner}, mit dem PDF als Kopie zur Information im Anhang dieser E-Mail.',
   m_paid='Du musst nichts tun: Die Rechnung ist bezahlt. Danke.',
   m_part='Du hast schon einen Teil bezahlt. Noch offen sind {residual}, fällig bis {due}.',
   m_open_due='Bitte bezahle sie bis {due}. Die Zahlungsangaben stehen im angehängten PDF.',
   m_open='Bitte bezahle sie. Die Zahlungsangaben stehen im angehängten PDF.',
   contact='Fragen zur Rechnung? Schreibe an {mail}.', mail='Rechnungs-E-Mail',
   foot='{company} · {legal} · {address} · USt-IdNr. {vat}', legal='Firmenname', address='Sitz', vat='Umsatzsteuer-ID',
   subj='Rechnung {{ object.name }} von halba', title='Rechnung {name}',
   rem_t=['Erinnerung: Rechnung {name}', 'Zweite Erinnerung: Rechnung {name}', 'Letzte Erinnerung: Rechnung {name}'],
   rem_lead=['Die Rechnung {name} über {total} für {partner} ist noch nicht bezahlt. Wenn du schon bezahlt hast, ignoriere diese E-Mail, und danke.',
             'Wir haben dir zur Rechnung {name} über {total} schon geschrieben, sie ist noch nicht bezahlt. Wenn du schon bezahlt hast, ignoriere diese E-Mail, und danke.',
             'Das ist die letzte Erinnerung zur Rechnung {name} über {total}, die noch nicht bezahlt ist. Wenn es ein Problem gibt, schreibe uns jetzt und wir finden eine Lösung.'],
   rem_subj=['Erinnerung: Rechnung {{ object.name }}', 'Zweite Erinnerung: Rechnung {{ object.name }}', 'Letzte Erinnerung: Rechnung {{ object.name }}'],
   rem_msg='Bitte zahle {residual}{by}. Die Zahlungsangaben stehen im angehängten PDF.', by=' bis {due}', sample_total='272,55 €', sample_resid='172,55 €', sample_due='31.01.2027'),
}

class R:
    """Renders either QWeb for Odoo (mode 'odoo') or the same email with sample values (mode 'sample')."""
    def __init__(self, lang, mode, state='open'):
        self.c, self.mode, self.state = L[lang], mode, state
    def v(self, key):
        c = self.c
        if self.mode == 'odoo':
            return f'<t t-out="{html.escape(VARS[key][0], quote=False)}"/>'
        if key == 'total': return c['sample_total']
        if key == 'residual': return c['sample_resid']
        if key == 'due': return c['sample_due']
        return html.escape(VARS[key][1])
    def fmt(self, s):
        c = self.c
        return s.format(partner=self.v('partner'), name=self.v('name'), total=self.v('total'), residual=self.v('residual'),
                        due=self.v('due'), mail=ph(c['mail']), company=self.v('company'), legal=ph(c['legal']),
                        address=ph(c['address']), vat=ph(c['vat']))
    def cond(self, expr, inner, kind='t-if', sample_on=True):
        """QWeb condition as an attribute on the element (a <tr> keeps its place inside the table); inline text goes in a span."""
        if self.mode != 'odoo': return inner if sample_on else ''
        attr = f'{kind}=""' if kind == 't-else' else f'{kind}="{html.escape(expr, quote=False)}"'
        if inner.startswith('<tr'): return inner.replace('<tr', f'<tr {attr}', 1)
        return f'<span {attr}>{inner}</span>'

def p(style, text, extra=''):
    return f'<p style="margin:0;{style}"{extra}>{text}</p>'

def row(label, value, bold=False):
    f = f"font-family:{SANS};"
    return (f'<tr><td style="padding:10px 0;border-top:1px solid {BORDER};{f}font-size:14px;line-height:20px;color:{MUTED};" valign="top">{label}</td>'
            f'<td align="right" style="padding:10px 0;border-top:1px solid {BORDER};{f}font-size:16px;line-height:22px;color:{INK};{"font-weight:700;" if bold else ""}" valign="top">{value}</td></tr>')

def body(lang, mode, kind='send', state='open', n=0):
    r = R(lang, mode, state); c = L[lang]
    f = f"font-family:{SANS};"
    due_row = r.cond('object.invoice_date_due', row(c['due_h'], r.v('due')))
    ref_row = r.cond('object.ref', row(c['r'], f'<span style="font-family:{MONO};font-size:14px;">{r.v("ref")}</span>'))
    if kind == 'send':
        title = r.fmt(c['title']); lead = r.fmt(c['lead'])
        status_val = (r.cond("object.payment_state in ('paid', 'in_payment')", c['s_paid'], 't-if', state == 'paid')
                      + r.cond("object.payment_state == 'partial'", c['s_part'], 't-elif', state == 'partial')
                      + r.cond('True', c['s_open'], 't-else', state == 'open'))
        rows = row(c['n'], r.v('name')) + ref_row + row(c['t'], r.v('total'), True) + due_row + row(c['st'], status_val)
        due_known = r.fmt(c['m_open_due']); no_due = r.fmt(c['m_open'])
        open_msg = r.cond('object.invoice_date_due', due_known, 't-if') + (r.cond('True', no_due, 't-else') if mode == 'odoo' else '')
        if mode == 'sample': open_msg = due_known
        msg = (r.cond("object.payment_state in ('paid', 'in_payment')", r.fmt(c['m_paid']), 't-if', state == 'paid')
               + r.cond("object.payment_state == 'partial'", r.fmt(c['m_part']), 't-elif', state == 'partial')
               + r.cond('True', open_msg, 't-else', state == 'open'))
    else:
        title = r.fmt(c['rem_t'][n]); lead = r.fmt(c['rem_lead'][n])
        rows = row(c['n'], r.v('name')) + ref_row + row(c['t'], r.v('total')) + row(c['rem'], r.v('residual'), True) + due_row
        by = r.cond('object.invoice_date_due', r.fmt(c['by']))
        msg = c['rem_msg'].format(residual=r.v('residual'), by=by)
    foot = r.fmt(c['foot'])
    # a hidden-from-nobody table layout: one column, left aligned, no images, light theme only
    return f'''<div style="margin:0;padding:0;{f}color:{INK};">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="width:100%;border-collapse:collapse;">
<tr><td style="padding:0 0 12px 0;font-family:{MONO};font-size:13px;line-height:16px;letter-spacing:1px;text-transform:uppercase;color:{BRAND};">{c["eyebrow"]}</td></tr>
<tr><td style="padding:0 0 12px 0;">{p(f + "font-size:28px;line-height:34px;font-weight:700;color:" + INK + ";", title).replace("<p ", "<h1 ", 1).replace("</p>", "</h1>")}</td></tr>
<tr><td style="padding:0 0 24px 0;">{p(f + "font-size:16px;line-height:26px;color:" + INK + ";", lead)}</td></tr>
<tr><td style="padding:0 0 24px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="width:100%;border-collapse:collapse;">{rows}</table></td></tr>
<tr><td style="padding:0 0 24px 0;">{p(f + "font-size:16px;line-height:26px;color:" + INK + ";", msg)}</td></tr>
<tr><td style="padding:0 0 24px 0;">{p(f + "font-size:14px;line-height:22px;color:" + MUTED + ";", r.fmt(c["contact"]))}</td></tr>
<tr><td style="padding:16px 0 0 0;border-top:1px solid {BORDER};">{p(f + "font-size:13px;line-height:20px;color:" + MUTED + ";", foot)}</td></tr>
</table>
</div>'''

def main(out):
    tj = {'note': 'Bodies for the Odoo mail templates (model account.move). Paste each file in the Code view of the body, in the matching language (Settings, Technical, Email Templates, translate with the globe icon). Light theme, tables, inline styles only.',
          'variables_from_brief': ['object.partner_id.name', 'object.name', 'object.ref', 'object.invoice_date_due', 'format_amount(object.amount_total, object.currency_id)', 'object.payment_state', 'object.company_id.name'],
          'to_verify_in_odoo': VERIFY, 'templates': {}}
    samples = {}
    for lang in L:
        d = os.path.join(out, lang); os.makedirs(d, exist_ok=True)
        c = L[lang]
        files = {'send': ('invoice-send', c['subj'])}
        open(os.path.join(d, 'invoice-send.html'), 'w').write(body(lang, 'odoo', 'send') + '\n')
        for i, name in enumerate(['reminder-1', 'reminder-2', 'reminder-3']):
            open(os.path.join(d, name + '.html'), 'w').write(body(lang, 'odoo', 'rem', n=i) + '\n')
            files[name] = (name, c['rem_subj'][i])
        tj['templates'][lang] = {k: {'file': f'{lang}/{v[0]}.html', 'subject': v[1]} for k, v in files.items()}
        samples[lang] = {'open': body(lang, 'sample', 'send', 'open'), 'partial': body(lang, 'sample', 'send', 'partial'), 'paid': body(lang, 'sample', 'send', 'paid'),
                         'reminder-1': body(lang, 'sample', 'rem', n=0), 'reminder-3': body(lang, 'sample', 'rem', n=2)}
    json.dump(tj, open(os.path.join(out, 'templates.json'), 'w'), ensure_ascii=False, indent=2)
    json.dump(samples, open(os.path.join(out, '_samples.json'), 'w'), ensure_ascii=False)
    print('ok', out)

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'out')
