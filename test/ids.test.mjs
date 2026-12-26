// Gli id dei componenti: senza `id` ogni istanza ha i suoi, quindi etichette, messaggi e pannelli puntano al proprio
// elemento anche con più istanze nella stessa pagina. Si guarda l'HTML del render lato server, che ha gli stessi id del
// browser. Si lancia con `npm test`.
import assert from "node:assert/strict";
import { test } from "node:test";
import { createElement as h } from "react";
import { renderToStaticMarkup } from "react-dom/server";
import { Drawer, IdleScreenUpload, Input, Modal, SegmentedControl, StaffPin, Tabs } from "../src/index.js";

const render = (...children) => renderToStaticMarkup(h("div", null, ...children));
const attr = (html, name) => [...html.matchAll(new RegExp(`\\s${name}="([^"]*)"`, "g"))].map((m) => m[1]);

/** Nessun id ripetuto e ogni riferimento (for, aria-labelledby, aria-describedby) porta a un id che esiste. */
function checkIds(html, atLeast) {
  const ids = attr(html, "id");
  assert.ok(ids.length >= atLeast, `attesi almeno ${atLeast} id, trovati ${ids.length}: ${ids}`);
  assert.deepEqual(ids.filter((id, i) => ids.indexOf(id) !== i), [], "id ripetuti");
  for (const ref of ["for", "aria-labelledby", "aria-describedby"].flatMap((name) => attr(html, name))) {
    assert.ok(ids.includes(ref), `"${ref}" non porta a nessun elemento`);
  }
  return ids;
}

test("due Input senza id: ogni etichetta porta al proprio campo", () => {
  const html = render(h(Input, { label: "Nome", hint: "Come in fattura" }), h(Input, { label: "Email", error: "Scrivi un indirizzo valido" }));
  checkIds(html, 4);
  const inputs = [...html.matchAll(/<input[^>]*?\sid="([^"]*)"/g)].map((m) => m[1]);
  assert.equal(inputs.length, 2);
  assert.deepEqual(attr(html, "for"), inputs);
  assert.deepEqual(attr(html, "aria-describedby"), [`${inputs[0]}-hint`, `${inputs[1]}-error`]);
});

test("Input: id esplicito, poi name, restano come prima", () => {
  const html = render(h(Input, { label: "A", id: "campo", name: "a" }), h(Input, { label: "B", name: "b" }));
  assert.deepEqual(attr(html, "id"), ["campo", "b"]);
  assert.deepEqual(attr(html, "for"), ["campo", "b"]);
});

const options = [{ value: "uno", label: "Uno" }, { value: "due", label: "Due" }];
const noop = () => {};
for (const [name, component, props, atLeast] of [
  ["Modal", Modal, { title: "Titolo", contained: true }, 2],
  ["SegmentedControl", SegmentedControl, { label: "Vista", options, value: "uno", onChange: noop }, 4],
  ["Tabs", Tabs, { label: "Vista", options, value: "uno", onChange: noop }, 4],
  ["Drawer", Drawer, { title: "Titolo", contained: true }, 2],
  ["IdleScreenUpload", IdleScreenUpload, {}, 2],
  ["StaffPin", StaffPin, {}, 2],
]) {
  test(`due ${name} senza id non hanno id in comune`, () => checkIds(render(h(component, props), h(component, props)), atLeast));
}

for (const [name, component, props, expected] of [
  ["Modal", Modal, { title: "Titolo", contained: true }, "mio-title"],
  ["Drawer", Drawer, { title: "Titolo", contained: true }, "mio-title"],
  ["SegmentedControl", SegmentedControl, { label: "Vista", options, value: "uno" }, "mio-uno"],
  ["Tabs", Tabs, { label: "Vista", options, value: "uno" }, "mio-uno"],
]) {
  test(`${name}: l'id esplicito resta quello scelto dall'app`, () => assert.equal(attr(render(h(component, { ...props, id: "mio" })), "id")[0], expected));
}
