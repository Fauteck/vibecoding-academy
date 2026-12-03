#!/usr/bin/env python3
"""Erzeugt die lokale Design-Vorschau unter _vorschau/design.html.

Warum ein Generator statt einer fertigen HTML-Datei im Repo: GitHub Pages
liefert diesen Repo-Baum unverändert aus (Quelle: Branch main, Pfad /,
dazu .nojekyll). Jede eingecheckte Seite wäre öffentlich erreichbar. Der
Ordner _vorschau/ steht in .gitignore, kommt also nie auf main und damit
nie auf die Live-Seite.

Die Vorschau kopiert keine Token-Werte. Sie bindet die echte CSS ein
(vendor/bootstrap, css/tokens.css, nav.css, footer.css, hero.css) und liest
jeden Wert zur Laufzeit per getComputedStyle. Aus css/tokens.css übernimmt
dieses Skript nur die NAMEN der Custom Properties, damit neue Tokens ohne
Nacharbeit in der Vorschau auftauchen.

Aufruf (aus dem Repo-Wurzelordner):
    python scripts/design_vorschau.py
    python -m http.server 8000
    → http://localhost:8000/_vorschau/design.html

Über http statt file://, weil Chromium Schriften von file:// blockiert und
die Vorschau sonst in der Ersatzschrift erscheint.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOKENS = ROOT / "css" / "tokens.css"
OUT_DIR = ROOT / "_vorschau"
OUT = OUT_DIR / "design.html"

# Nur Deklarationen im :root-Block, nicht var(--x)-Verweise.
DECL = re.compile(r"^\s*(--[a-z0-9-]+)\s*:", re.MULTILINE)


def token_names() -> list[str]:
    css = TOKENS.read_text(encoding="utf-8")
    start = css.index(":root")
    end = css.index("\n}", start)
    seen: list[str] = []
    for name in DECL.findall(css[start:end]):
        if name not in seen:
            seen.append(name)
    return seen


PAGE = r"""<!DOCTYPE html>
<html lang="de" data-depth="1">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="robots" content="noindex">
  <title>Design-Vorschau – Vibecoding Academy</title>
  <!--
    Erzeugt von scripts/design_vorschau.py — nicht von Hand ändern, nicht
    einchecken (_vorschau/ steht in .gitignore). Sichtprüfung laut DESIGN.md,
    Abschnitt „Agent Prompt Guide“.
  -->
  <link href="../vendor/bootstrap/bootstrap.min.css" rel="stylesheet">
  <link rel="stylesheet" href="../vendor/fontawesome/css/all.min.css">
  <link rel="stylesheet" href="../css/tokens.css">
  <link rel="stylesheet" href="../css/nav.css">
  <link rel="stylesheet" href="../css/footer.css">
  <link rel="stylesheet" href="../css/hero.css">
  <style>
    /* Nur das Gerüst der Vorschau selbst — alles Gezeigte kommt aus der echten CSS. */
    body { background: var(--bg-page); }
    .pv-wrap { max-width: 1200px; margin: 0 auto; padding: var(--space-6) var(--space-5); }
    .pv-note { font-size: var(--font-size-sm); color: var(--text-muted); margin-bottom: var(--space-6); }
    .pv-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); gap: var(--space-4); }
    .pv-swatch { background: var(--bg-card-solid); border: 1px solid var(--border-color); border-radius: var(--border-radius-card); overflow: hidden; font-size: var(--font-size-xs); }
    .pv-swatch-color { height: 56px; border-bottom: 1px solid var(--border-color); }
    .pv-swatch-body { padding: var(--space-2) var(--space-3); }
    .pv-swatch-body code { font-family: var(--font-mono); color: var(--text-primary); }
    .pv-ok { color: var(--success-strong); font-weight: var(--font-weight-semibold); }
    .pv-bad { color: var(--danger-strong); font-weight: var(--font-weight-semibold); }
    .pv-row { display: flex; flex-wrap: wrap; gap: var(--space-5); align-items: center; margin-bottom: var(--space-4); }
    .pv-box { width: 120px; height: 80px; background: var(--bg-card-solid); display: flex; align-items: center; justify-content: center; font-size: var(--font-size-xs); font-family: var(--font-mono); text-align: center; white-space: pre-line; }
    .pv-space { height: 14px; background: var(--primary-color); border-radius: 2px; }
    .pv-space-row { display: grid; grid-template-columns: 160px 1fr; align-items: center; gap: var(--space-3); font-family: var(--font-mono); font-size: var(--font-size-xs); margin-bottom: var(--space-2); }
    .pv-gradient { height: 48px; border-radius: var(--border-radius-card); margin-bottom: var(--space-2); }
    .pv-section { margin-bottom: var(--space-7); }
    .pv-type > * { margin-bottom: var(--space-3); }
    .pv-dark-ground { background: var(--secondary-color); padding: var(--space-5); border-radius: var(--border-radius-card); }
  </style>
</head>
<body>
  <nav id="site-nav"></nav>

  <main class="pv-wrap">
    <h1 class="t-h1">Design-Vorschau</h1>
    <p class="pv-note">
      Lokale Sichtprüfung, erzeugt von <code>scripts/design_vorschau.py</code>. Alle Werte
      liest die Seite zur Laufzeit aus <code>css/tokens.css</code>. Kontrast in den
      Farbkarten: gegen Weiß und gegen <code>--bg-page</code>, grün ab 4,5:1 (Text),
      bernstein 3–4,5:1 (nur Grafik/Großschrift). Die Academy hat keinen Dunkelmodus;
      deshalb gibt es nur die helle Ansicht.
    </p>

    <div class="numbered-sections">

      <section class="pv-section">
        <div class="section-header numbered">
          <span class="section-eyebrow">Farben</span>
          <h2 class="section-title-lg">Alle Farb-Tokens aus tokens.css</h2>
        </div>
        <div class="pv-grid" id="pv-colors"></div>
      </section>

      <section class="pv-section">
        <div class="section-header numbered">
          <span class="section-eyebrow">Verläufe</span>
          <h2 class="section-title-lg">Gradient-Tokens</h2>
        </div>
        <div id="pv-gradients"></div>
      </section>

      <section class="pv-section">
        <div class="section-header numbered">
          <span class="section-eyebrow">Schrift</span>
          <h2 class="section-title-lg">Überschriften und Typo-Helfer</h2>
        </div>
        <div class="pv-type">
          <h1>h1 – IBM Plex Sans Condensed 700</h1>
          <h2>h2 – IBM Plex Sans Condensed 700</h2>
          <h3>h3 – IBM Plex Sans (bewusst nicht Condensed)</h3>
          <div class="pv-dark-ground"><div class="t-display">.t-display auf dunklem Grund</div></div>
          <div class="t-h1">.t-h1</div>
          <div class="t-h2">.t-h2</div>
          <div class="t-h3">.t-h3</div>
          <div class="t-section-title"><i class="fas fa-route" aria-hidden="true"></i>.t-section-title mit Icon</div>
          <div class="t-section-label">.t-section-label</div>
          <div><span class="t-brand-name">.t-brand-name</span><br><span class="t-brand-subtitle">.t-brand-subtitle</span></div>
          <p class="t-lead">.t-lead – hervorgehobener Einstiegsabsatz.</p>
          <p class="t-body">.t-body – Fließtext mit lockerer Zeilenhöhe. Im Inhalt begrenzt <code>--measure</code> die Zeilenlänge.</p>
          <p class="t-muted">.t-muted – Nebeninformation.</p>
          <p>Inline-Code: <span class="t-mono">.t-mono</span></p>
        </div>
      </section>

      <section class="pv-section">
        <div class="section-header numbered">
          <span class="section-eyebrow">Abstände</span>
          <h2 class="section-title-lg">4-px-Raster</h2>
        </div>
        <div id="pv-spaces"></div>
      </section>

      <section class="pv-section">
        <div class="section-header numbered">
          <span class="section-eyebrow">Formen und Tiefe</span>
          <h2 class="section-title-lg">Radien und Schatten</h2>
        </div>
        <div class="pv-row" id="pv-radii"></div>
        <div class="pv-row" id="pv-shadows"></div>
      </section>

      <section class="pv-section">
        <div class="section-header numbered">
          <span class="section-eyebrow">Bausteine</span>
          <h2 class="section-title-lg">Echte Klassen aus css/</h2>
        </div>

        <div class="hero-section">
          <div class="hero-inner">
            <h1>.hero-section</h1>
            <p>Geteilte Kopfzone aus css/hero.css, Standard-Verlauf.</p>
            <div class="hero-actions">
              <a class="hero-cta" href="#pv-colors">.hero-cta</a>
            </div>
          </div>
        </div>

        <div class="pv-row">
          <a class="site-nav-cta" href="#pv-colors">.site-nav-cta</a>
          <a class="site-nav-cta active" href="#pv-colors">.site-nav-cta.active</a>
          <a class="site-nav-link" href="#pv-colors">.site-nav-link</a>
          <a class="site-nav-link active" href="#pv-colors">.site-nav-link.active</a>
        </div>

        <div class="card p-4 mb-4">
          <div class="section-header">
            <h3 class="t-h3 mb-0">.card mit .section-header</h3>
          </div>
          <p class="t-body mb-0">Durchscheinende Karte (<code>--bg-card</code>) mit Rahmen; unter 991.98 px dichter.</p>
        </div>
      </section>

    </div>
  </main>

  <footer id="site-footer"></footer>

  <script src="../vendor/bootstrap/bootstrap.bundle.min.js"></script>
  <script src="../js/components.js"></script>
  <script>
  (function () {
    'use strict';
    /* Namen aus css/tokens.css, eingesetzt vom Generator. Werte: nur zur Laufzeit. */
    var NAMES = __TOKEN_NAMES__;
    var root = getComputedStyle(document.documentElement);
    function val(n) { return root.getPropertyValue(n).trim(); }

    var probe = document.createElement('span');
    document.body.appendChild(probe);
    function rgba(str) {
      probe.style.color = '';
      probe.style.color = str;
      if (!probe.style.color) return null;
      var m = getComputedStyle(probe).color.match(/[\d.]+/g);
      if (!m) return null;
      return { r: +m[0], g: +m[1], b: +m[2], a: m[3] === undefined ? 1 : +m[3] };
    }
    function over(c, bg) {
      return { r: c.r * c.a + bg.r * (1 - c.a), g: c.g * c.a + bg.g * (1 - c.a), b: c.b * c.a + bg.b * (1 - c.a), a: 1 };
    }
    function lum(c) {
      return [c.r, c.g, c.b].map(function (v) {
        v /= 255;
        return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
      }).reduce(function (s, v, i) { return s + v * [0.2126, 0.7152, 0.0722][i]; }, 0);
    }
    function ratio(a, b) {
      var x = lum(a), y = lum(b);
      return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05);
    }
    function badge(r) {
      var s = document.createElement('span');
      s.className = r >= 4.5 ? 'pv-ok' : 'pv-bad';
      if (r >= 3 && r < 4.5) s.style.color = 'var(--warning-strong)';
      s.textContent = r.toFixed(2).replace('.', ',') + ':1';
      return s;
    }
    function el(tag, cls, text) {
      var e = document.createElement(tag);
      if (cls) e.className = cls;
      if (text !== undefined) e.textContent = text;
      return e;
    }

    var white = { r: 255, g: 255, b: 255, a: 1 };
    var page = rgba(val('--bg-page')) || white;

    var colors = document.getElementById('pv-colors');
    var gradients = document.getElementById('pv-gradients');
    var spaces = document.getElementById('pv-spaces');
    var radii = document.getElementById('pv-radii');
    var shadows = document.getElementById('pv-shadows');

    NAMES.forEach(function (n) {
      var v = val(n);
      if (!v) return;
      if (/gradient\(/.test(v)) {
        var g = el('div', 'pv-gradient'); g.style.background = 'var(' + n + ')';
        gradients.appendChild(g);
        gradients.appendChild(el('p', 't-muted', n));
        return;
      }
      if (/^--space-/.test(n)) {
        var row = el('div', 'pv-space-row');
        row.appendChild(el('span', '', n + ' · ' + v));
        var bar = el('div', 'pv-space'); bar.style.width = 'var(' + n + ')';
        row.appendChild(bar);
        spaces.appendChild(row);
        return;
      }
      if (/^--(border-)?radius-/.test(n)) {
        var rb = el('div', 'pv-box', n + '\n' + v);
        rb.style.borderRadius = 'var(' + n + ')';
        rb.style.border = '1px solid var(--border-color)';
        radii.appendChild(rb);
        return;
      }
      if (/^--shadow-/.test(n)) {
        var sb = el('div', 'pv-box', n);
        sb.style.boxShadow = 'var(' + n + ')';
        sb.style.borderRadius = 'var(--border-radius-card)';
        shadows.appendChild(sb);
        return;
      }
      var c = rgba(v);
      if (!c || /^-?[\d.]+(px|rem|em|ch|s|ms)?$/.test(v)) return;
      var card = el('div', 'pv-swatch');
      var sw = el('div', 'pv-swatch-color'); sw.style.background = 'var(' + n + ')';
      card.appendChild(sw);
      var body = el('div', 'pv-swatch-body');
      body.appendChild(el('code', '', n));
      body.appendChild(el('div', '', v));
      var onWhite = over(c, white), onPage = over(c, page);
      var l1 = el('div', '', 'als Text auf Weiß ');
      l1.appendChild(badge(ratio(onWhite, white)));
      var l2 = el('div', '', 'auf --bg-page ');
      l2.appendChild(badge(ratio(onPage, page)));
      var l3 = el('div', '', 'Weiß darauf ');
      l3.appendChild(badge(ratio(white, onPage)));
      body.appendChild(l1); body.appendChild(l2); body.appendChild(l3);
      if (c.a < 1) body.appendChild(el('div', 't-muted', 'halbtransparent – gemischt gerechnet'));
      card.appendChild(body);
      colors.appendChild(card);
    });
    probe.remove();
  })();
  </script>
</body>
</html>
"""


def main() -> None:
    names = token_names()
    OUT_DIR.mkdir(exist_ok=True)
    OUT.write_text(PAGE.replace("__TOKEN_NAMES__", json.dumps(names)), encoding="utf-8")
    print(f"{OUT.relative_to(ROOT)} geschrieben ({len(names)} Token-Namen).")
    print("Ansehen: python -m http.server 8000, dann http://localhost:8000/_vorschau/design.html")


if __name__ == "__main__":
    main()
