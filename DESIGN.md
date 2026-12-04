---
# Vibecoding Academy — Design System
# Format: design.md (https://github.com/google-labs-code/design.md)
version: "1.0.0"
updated: "2026-12-03"
project: "Vibecoding Academy"
url: "https://academy.niklasfauteck.de/"
tokens:
  colors:
    primary:
      value: "#5B8BD6"
      usage: "graphic accent only — lines, borders, icons, focus ring, gradients, large display text. Not for body-size text, not as a fill under white text (3.44:1)"
    secondary:
      value: "#3D5A8C"
      usage: "navbar, footer, brand name — dark anchor for the primary palette"
    success:
      value: "#5CC6A7"
      usage: "positive feedback, success states, completed items"
    danger:
      value: "#D46B6B"
      usage: "errors, negative values, destructive actions"
    warning:
      value: "#D4A55B"
      usage: "warnings, caution states"
    info:
      value: "#6BB8D4"
      usage: "informational hints — cyan-teal, analogous to primary"
    primary-strong:
      value: "#3466B8"
      usage: "brand blue as text (links, labels, active nav) and as fill under white text (CTA buttons, badges) — 5.62:1 with white, 5.00:1 on bg-page"
    success-strong:
      value: "#24785F"
      usage: "success color as text — 4.76:1 on bg-page"
    danger-strong:
      value: "#B54848"
      usage: "danger color as text — 4.69:1 on bg-page"
    warning-strong:
      value: "#8A6220"
      usage: "warning color as text — 4.85:1 on bg-page"
    info-strong:
      value: "#2A6F8A"
      usage: "info color as text — 5.00:1 on bg-page"
    bg-page:
      value: "#EEF2F7"
      usage: "page background"
    bg-card:
      value: "rgba(255, 255, 255, 0.78)"
      usage: "card background on desktop — slightly translucent so the page ground shows through"
    bg-card-mobile:
      value: "rgba(255, 255, 255, 0.88)"
      usage: "card background on mobile — denser, because the decorative ground is busier at small widths"
    text-primary:
      value: "#2D3748"
      usage: "body text, headings — warm dark blue-gray"
    text-muted:
      value: "#5E697D"
      usage: "secondary labels, nav links in default state — 4.93:1 on bg-page (was #7A8599 at 3.31:1 until 2026-12-03)"
    border:
      value: "#D4DCE8"
      usage: "borders, dividers — slightly blue-tinted to harmonize with palette"
    white:
      value: "#FFFFFF"
      usage: "CTA button text, footer link hover, card base"
  typography:
    font-family:
      value: "'IBM Plex Sans', 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif"
      usage: "all text — IBM Plex Sans variable font, loaded from /vendor; system stack as fallback"
    font-size-base:
      value: "1rem"
      usage: "body text baseline (= 16px)"
    font-size-sm:
      value: "0.85rem"
      usage: "footer copy, CTA button label"
    font-size-xs:
      value: "0.75rem"
      usage: "nav brand subtitle"
    font-size-nav:
      value: "0.9rem"
      usage: "navigation link labels"
    font-size-brand:
      value: "1.5rem"
      usage: "navbar brand name"
    font-size-contact:
      value: "1.1rem"
      usage: "footer contact link (prominent)"
    font-weight-medium:
      value: "500"
      usage: "nav links, lead text, subtitles"
    font-weight-semibold:
      value: "600"
      usage: "brand name, CTA button, headings, contact link"
    line-height-base:
      value: "1.5"
      usage: "body text — comfortable reading rhythm"
    letter-spacing-brand:
      value: "-0.02em"
      usage: "brand name — tight tracking improves cohesion at display sizes"
    letter-spacing-subtitle:
      value: "0.05em"
      usage: "uppercase subtitles — wide tracking reinforces small-caps aesthetic"
  spacing:
    1:
      value: "0.25rem"
      px: "4px"
      usage: "micro gaps, separator margins (footer-sep)"
    2:
      value: "0.5rem"
      px: "8px"
      usage: "hamburger bar gaps, button vertical padding, footer-contact margin"
    3:
      value: "0.75rem"
      px: "12px"
      usage: "section header left padding, CTA button padding"
    4:
      value: "1rem"
      px: "16px"
      usage: "base unit — nav vertical padding, footer padding, section-header margin-bottom"
    5:
      value: "1.5rem"
      px: "24px"
      usage: "mobile nav inner padding, card inner, mobile page top"
    6:
      value: "2rem"
      px: "32px"
      usage: "section margins (section-header margin-top)"
    7:
      value: "3rem"
      px: "48px"
      usage: "desktop nav link gap, footer margin-top, page bottom padding"
  radii:
    card:
      value: "10px"
      usage: "standard content cards"
    button:
      value: "6px"
      usage: "CTA buttons — softer than pill, more structured than square"
    pill:
      value: "999px"
      usage: "badges, KPI chips — fully rounded"
  shadows:
    sm:
      value: "0 1px 8px rgba(0, 0, 0, 0.04)"
      usage: "navbar — subtle lift, anchors nav without heaviness"
    md:
      value: "0 4px 12px rgba(0, 0, 0, 0.06)"
      usage: "cards, panels, sections at rest — and dropdown menus"
    lg:
      value: "0 8px 24px rgba(0, 0, 0, 0.08)"
      usage: "the same surfaces on hover — one step up, never a new value"
    xl:
      value: "0 12px 32px rgba(0, 0, 0, 0.14)"
      usage: "elements floating over content — back-to-top button, image hover"
    focus-ring:
      value: "0 0 0 3px rgba(91, 139, 214, 0.15)"
      usage: "focused form controls — brand-tinted, replaces the browser ring"
    cta:
      value: "0 4px 20px rgba(91, 139, 214, 0.25)"
      usage: "brand-tinted glow under a resting accent element"
    cta-hover:
      value: "0 6px 20px rgba(91, 139, 214, 0.35)"
      usage: "the same glow on hover — CTA buttons in nav and contact page"
    polaroid:
      value: "0 18px 40px rgba(61, 90, 140, 0.22), 0 2px 6px rgba(0, 0, 0, 0.08)"
      usage: "the tilted portrait card on ueber-mich — two layers, one token"
  transitions:
    fast:
      value: "0.2s ease"
      usage: "color changes, opacity — hover states, hamburger bar animation"
    medium:
      value: "0.3s ease"
      usage: "layout changes — reserved for dropdown slide-in"
  z-index:
    subnav:
      value: 1025
      usage: "fixed bars that deliberately sit below the navbar"
    nav:
      value: 1030
      usage: "fixed navigation bar — always above page content"
    dropdown:
      value: 1040
      usage: "mobile nav dropdown — above navbar background"
    modal:
      value: 1050
      usage: "modal dialogs — reserved for future use"
    toast:
      value: 1060
      usage: "toast / flash notifications — topmost UI layer"
  gradients:
    nav:
      value: "linear-gradient(135deg, {colors.primary}, {colors.secondary})"
      usage: "navbar active indicators, accent elements"
    hero:
      value: "linear-gradient(135deg, rgba(61, 90, 140, 0.22), rgba(91, 139, 214, 0.15))"
      usage: "hero section overlay — applied over the background image"
    hero-landing:
      value: "linear-gradient(135deg, {colors.primary-strong} 0%, #1F6E9C 45%, #2A77A6 100%)"
      usage: "landing-page hero (index.html), token --gradient-hero-landing; white text ≥ 4.56:1 at the lightest pixel under the text (a11y-003)"
  breakpoints:
    mobile-sm:
      value: "600px"
      usage: "small phones — tighter nav inner padding"
    mobile:
      value: "968px"
      usage: "navigation breakpoint — hamburger replaces desktop links"
    hero-stack:
      value: "768px"
      usage: "hero action row stacks vertically (css/hero.css)"
    tablet:
      value: "991.98px"
      usage: "card-density breakpoint — card background becomes denser, hero loses its rounded bottom"
accessibility:
  wcag-target: "AA"
  focus-style: "2px solid {colors.primary}, offset 3px; white inside .footer and .hero-section"
  contrast:
    - pair: "text-primary (#2D3748) on bg-page (#EEF2F7)"
      ratio: "10.5:1"
      status: "AAA"
    - pair: "text-primary (#2D3748) on white (#FFFFFF)"
      ratio: "11.8:1"
      status: "AAA"
    - pair: "white (#FFFFFF) on secondary (#3D5A8C)"
      ratio: "6.9:1"
      status: "AA"
      note: "Navbar, footer — close to AAA threshold (7:1)"
    - pair: "text-muted (#5E697D) on bg-page (#EEF2F7)"
      ratio: "4.93:1"
      status: "AA"
    - pair: "primary-strong (#3466B8) on bg-page (#EEF2F7)"
      ratio: "5.00:1"
      status: "AA"
      note: "Brand blue as text"
    - pair: "white (#FFFFFF) on primary-strong (#3466B8)"
      ratio: "5.62:1"
      status: "AA"
      note: "Filled CTA buttons and badges"
    - pair: "white (#FFFFFF) on landing hero gradient (lightest pixel under text)"
      ratio: "4.56:1 (lead text, 95 % white, 320 px); h1 ≥ 5.06:1"
      status: "AA"
      note: "Measured on rendered pixels at 320–1440 px"
    - pair: "white 80 % on secondary (#3D5A8C)"
      ratio: "5.11:1"
      status: "AA"
      note: "Footer base text and separators (was 70 % = 4.36:1)"
    - pair: "primary (#5B8BD6) on bg-page (#EEF2F7)"
      ratio: "3.06:1"
      status: "graphics / large text only"
      note: "Lines, borders, icons, focus ring. Never body-size text, never under white text."
  resolved-issues:
    - id: "a11y-001"
      resolved: "2026-12-03"
      description: "White text on primary-color CTA buttons (3.44:1). Fills under white text now use primary-strong (5.62:1)."
    - id: "a11y-002"
      resolved: "2026-12-03"
      description: "text-muted at 3.31:1 carried nav links and labels. Darkened to #5E697D (4.93:1); the page-level override #6E7B91 in index.html and 404.html was removed."
    - id: "a11y-003"
      resolved: "2026-12-03"
      description: "White text on the light landing-page hero gradient (2.17:1). Gradient moved to the text tier of the same hue run (--gradient-hero-landing); lightest pixel under text now 4.56:1."
    - id: "a11y-004"
      resolved: "2026-12-03"
      description: "text-muted directly on the photo ground (content-bg under a 45 % veil) fell to 2.97–3.32:1 at the darkest streaks. Those spots (landing-page eyebrows, note under the closing CTA, tagline on Über mich) now use text-primary: ≥ 6.30:1 at the darkest pixel."
---

# Vibecoding Academy — Design System

> **Source of truth** for all visual decisions in this repository.
> Tokens give agents exact values. Prose tells them *why* those values exist and how to apply them.
>
> Machine-readable tokens are in the YAML front matter above.
> The sections below explain rationale, constraints, and application rules.

---

> **Kurz:** Helle, ruhige Auftritts-Seite in einer Blau-Familie: kühler bläulicher Grund, halbdurchsichtige weiße Karten, Überschriften in IBM Plex Sans Condensed, CTAs mit leichtem Hover-Lift.

## Overview

**Atmosphäre.** Eine ruhige, helle Auftritts-Seite in einer einzigen Blau-Familie: kühler,
leicht bläulicher Grund (`--bg-page`), halbdurchsichtige weiße Karten mit feinem Rahmen,
Überschriften in der schmalen IBM Plex Sans Condensed, Fließtext in IBM Plex Sans. Farbe
setzt das Markenblau sparsam als Linie, Icon und Verlauf; dunkle Flächen (Navbar-CTA aktiv,
Footer) tragen `--secondary-color`. Die Seite will einladen, nicht bedienen — deshalb weicht
sie an einigen Stellen bewusst vom geteilten Fauteck-Design-System der Werkzeug-Apps ab
(Tabelle direkt hier drunter).

### Abweichungen vom geteilten Fauteck-System

Das geteilte System (Wiki „Fauteck Design-System (geteilt)“) beschreibt Bootstrap-Werkzeug-Apps.
Die Academy ist eine statische Marketing- und Workshop-Seite und weicht benannt ab:

| Geteiltes System | Academy | Wo im Code |
|---|---|---|
| Inter als Hausschrift | IBM Plex Sans / Sans Condensed / Mono | `css/tokens.css` (`@font-face`, `--font-*`) |
| Sans auch für Überschriften | `h1`/`h2` in IBM Plex Sans **Condensed** 700 | `css/tokens.css`, *Headline Layer* |
| Eigene Farbskala der Apps | Eigene Palette um `#5B8BD6` / `#3D5A8C`, eigener Token-Satz, keine Bootstrap-Variablen-Brücke (`--bs-*` nur lokal am Akkordeon der Startseite) | `css/tokens.css` `:root` |
| Flache Schatten, kein Hover-Lift | CTAs heben sich: `translateY(-1px)` + markenblauer Schatten (`.site-nav-cta`), `translateY(-2px)` + `--shadow-xl` (`.hero-cta`) | `css/nav.css`, `css/hero.css` |
| Card-Radius 12 px, Button-Radius 8 px | Token: Karte 10 px, Button 6 px; Startseite und 404 überschreiben die Karte auf 12 px, die großen CTAs (`.hero-cta`, `.cta-btn`) setzen 8 px als Literal | `css/tokens.css`, `index.html`, `css/hero.css`, `kontakt/index.html` |
| Seitenleiste 240 px, mobile Leisten oben/unten, FAB | Feste obere Navbar, Hamburger-Dropdown ≤ 968 px, kein FAB, keine untere Navigation | `css/nav.css`, `js/components.js` |
| Umschaltpunkt 992 px | Navigation schaltet bei **968 px**, Karten/Hero bei 991.98 px | `css/nav.css`, `css/tokens.css`, `css/hero.css` |

Bewegung ist überall durch einen `prefers-reduced-motion`-Wächter abgeschaltet
(`css/tokens.css` global, dazu eigene Wächter für die Lifts in `nav.css` und `hero.css`).
Es gibt **keinen Dunkelmodus** (`prefers-color-scheme` kommt in `css/` und den Seiten nicht vor).

### Philosophy

The design system rests on three principles:

1. **Static simplicity** — No build pipeline, no CSS preprocessor. Every token is a CSS custom property in `css/tokens.css`. A single file change propagates globally — including the workshop deck: since 2026-12-03 `wiki/workshop-deck/colors_and_type.css` imports `tokens.css` into a cascade layer and resets its page-level base rules (reset, headline layer) to browser defaults, so the deck takes the values without its layout changing. Its editorial palette (`--ink`, `--paper`, terminal colours) stays deck-local; `--accent`/`--accent-2` point to `--primary-color`/`--info-color`.
2. **Self-hosted variable font** — IBM Plex Sans is loaded as a WOFF2 variable font from `/vendor/ibm-plex-sans/`. The Segoe UI system stack is kept as a fallback. The variable font covers weights 100–700 with a single file, so no extra requests for bold or italic. IBM Plex Sans has no black cut; 700 is the ceiling (axis read from the shipped `.woff2` with fontTools, 2026-08).
3. **No backdrop-filter** — the site carried 43 `backdrop-filter: blur()` declarations across eleven files until 2026-08-31. Removed after measuring what they were worth: on the hero badges the effect was named for, switching it off moved no pixel by more than **2 of 255**, and 0 % of pixels by more than 2. Only the three legal pages, where a `.card` lies over the decorative wave ground, showed any difference at all — mean 1.2–1.9 of 255. A compositing layer per card is a real cost; that was not a real effect. Cards keep their slightly translucent background, so the ground still shows through, just unblurred.

---

## Colors

### Palette rationale

The palette is derived from the hero background image (`images/content-bg.jpg`), a blue-toned abstract texture. All hues are members of the same blue family, giving the UI a cohesive, calm character without strong contrast clashes between sections.

| CSS variable | Value | Usage |
|---|---|---|
| `--primary-color` | `#5B8BD6` | Graphic accent — lines, borders, icons, focus ring, gradients. **Not** text, **not** a fill under white text |
| `--secondary-color` | `#3D5A8C` | Dark anchor — navbar, footer, brand |
| `--success-color` | `#5CC6A7` | Positive feedback |
| `--danger-color` | `#D46B6B` | Errors, destructive |
| `--warning-color` | `#D4A55B` | Caution |
| `--info-color` | `#6BB8D4` | Informational |
| `--bg-page` | `#EEF2F7` | Page surface |
| `--bg-card` | `rgba(255,255,255,0.78)` | Card surface (semi-transparent) |
| `--text-primary` | `#2D3748` | Body text |
| `--text-muted` | `#5E697D` | Secondary labels, nav links at rest (4.93:1; was `#7A8599` until 2026-12-03) |
| `--border-color` | `#D4DCE8` | Dividers, borders |

### App-specific color overrides

Apps may override palette tokens inside their inline `<style>` block. This is intentional — apps are self-contained. Example from `index.html`:

```css
/* Landing page — slightly more opaque cards, larger radius */
--bg-card: rgba(255, 255, 255, 0.72);
--border-radius-card: 12px;
```

Start every new app with the base tokens. Override only when the app's visual context genuinely requires it, and document why.

### Textstufen (`--*-strong`)

Die Markenfarbe und die Signalfarben sind hell genug für Grafik (≥ 3:1), aber nicht für Text.
Seit 2026-12-03 gibt es zu jeder eine abgedunkelte Textstufe im gleichen Farbton. Regel:
**Linie, Rahmen, Icon, Verlauf → Grundfarbe; Schrift oder gefüllte Fläche unter weißer Schrift →
`-strong`.** Gleiche Entscheidung wie in den Werkzeug-Apps (Marken-Blau für Text abdunkeln,
für Grafik behalten).

| Token | Wert | auf `--bg-page` | mit Weiß | Einsatz |
|---|---|---|---|---|
| `--primary-strong` | `#3466B8` | 5.00:1 | 5.62:1 | Links, Labels, aktiver Nav-Link, `--fg-accent`; Füllung von `.site-nav-cta`, `.cta-btn`, `.contact-link`, Plaketten |
| `--success-strong` | `#24785F` | 4.76:1 | 5.35:1 | Erfolg als Text (Blog-Plakette, Wochenendplanung) |
| `--danger-strong` | `#B54848` | 4.69:1 | 5.27:1 | Fehlertext (Projekt-Viewer) |
| `--warning-strong` | `#8A6220` | 4.85:1 | 5.46:1 | Warnung als Text (Blog-Plakette) |
| `--info-strong` | `#2A6F8A` | 5.00:1 | 5.62:1 | Info als Text (Blog-Plakette) |

Die Werte stehen nur in `css/tokens.css`; die Tabelle nennt sie zur Begründung.

### Gradients

| Token | Value | Use |
|---|---|---|
| `--gradient-nav` | `linear-gradient(135deg, #5B8BD6, #3D5A8C)` | Navbar active indicators |
| `--gradient-hero` | `linear-gradient(135deg, rgba(61,90,140,.22), rgba(91,139,214,.15))` | Hero section overlay |
| `--gradient-hero-landing` | `linear-gradient(135deg, var(--primary-strong), #1F6E9C 45%, #2A77A6)` | Landing-page hero (`index.html`). Same blue → petrol run as before, in the text tier |

Under white text every hero starts at `--primary-strong`, never at `--primary-color`: the shared
`css/hero.css` gradient runs `--primary-strong` → `--secondary-color` (white ≥ 5.1:1 on Wiki and
Projekte; with `--primary-color` it was 4.37:1 on phones). Same for the page headers of the blog and
the weekend planner.

Both gradients run at 135° (diagonal, top-left → bottom-right), matching the implied direction of the hero background image.

### Accessibility & contrast

**Target:** WCAG 2.1 AA.

#### Focus style

All interactive elements receive a visible keyboard focus ring via `:focus-visible`:

```css
:focus-visible {
  outline: 2px solid var(--primary-color);
  outline-offset: 3px;
  border-radius: 3px;
}
```

`border-radius: 3px` softens the ring on rounded elements without requiring per-component overrides.

On dark and brand-blue grounds the blue ring disappears (2.01:1 on `--secondary-color`, about 1:1
on the hero gradient). `.footer :focus-visible` and `.hero-section :focus-visible` therefore switch
`outline-color` to `--bg-white` (6.91:1 on the footer).

#### Contrast ratios

| Pair | Ratio | WCAG |
|---|---|---|
| `text-primary` on `bg-page` | 10.66:1 | **AAA** ✓ |
| `text-primary` on white | 11.99:1 | **AAA** ✓ |
| white on `secondary` | 6.91:1 | **AA** ✓ |
| `text-muted` on `bg-page` | 4.93:1 | **AA** ✓ |
| `primary-strong` on `bg-page` | 5.00:1 | **AA** ✓ |
| white on `primary-strong` | 5.62:1 | **AA** ✓ |
| `primary` on white | 3.44:1 | graphics / large text only |
| `primary` on `bg-page` | 3.06:1 | graphics / large text only |
| `primary` (focus ring) on `secondary` | 2.01:1 | ✗ — therefore white ring in `.footer` and `.hero-section` |
| white on landing hero (lightest pixel under text) | 4.56:1 | **AA** ✓ |
| white 80 % (footer text) on `secondary` | 5.11:1 | **AA** ✓ |
| `primary-strong` as default link colour (Bootstrap `--bs-link-color`) on white | 5.62:1 | **AA** ✓ |

Ratios are computed, not estimated: the design preview (see *Agent Prompt Guide → Sichtprüfung*)
recalculates them at runtime from the real tokens.

#### Resolved issues

**a11y-001 — CTA button contrast** (resolved 2026-12-03)
White text on `--primary-color` yielded 3.44:1. Every fill under white text now takes
`--primary-strong` (5.62:1); brand blue stays the graphic accent.

**a11y-002 — text-muted** (resolved 2026-12-03)
`--text-muted` at 3.31:1 carried nav links, subtitles and labels — text, so 4.5:1 applies regardless
of touch-target size. Darkened to `#5E697D` (4.93:1). The page-level override `#6E7B91` (3.81:1) in
`index.html` and `404.html` was removed.

**a11y-003 — light end of the landing-page hero gradient** (resolved 2026-12-03)
The gradient ran `#5B8BD6` → `#6BB8D4` → `#8fbfd8`; white lead text reached 2.17:1 at the lightest
pixel under the text. Of the three options (darken the gradient where text sits, scrim behind the text,
dark text) the darker gradient changes the look least: same diagonal blue → petrol run, just in the
text tier (`--gradient-hero-landing`). A scrim needed about 70 % navy to pass and read as a dark blot
in the middle; dark text would have flipped the hero's typography. Measured on rendered pixels at
320, 390, 768, 1024 and 1440 px: lead text ≥ 4.56:1, `h1` ≥ 5.06:1, "Ablauf ansehen" ≥ 4.56:1.

**a11y-004 — `text-muted` directly on the photo ground** (resolved 2026-12-03)
Where muted text sits directly on the page background image (`content-bg` under a 45 % veil), not on a
card, the darkest streaks under the text reach `#a6c2db`; `--text-muted` fell to 2.97–3.32:1 there.
A stronger veil would have needed about 85 % and wiped out the image. Decision (Niklas): those spots
take `--text-primary` — section eyebrows on the landing page, the note under the closing CTA box and
the tagline on *Über mich*. Measured at 1440 and 390 px against the rendered viewport: darkest pixel
≥ 6.30:1. The role descriptions in the landing-page accordion stay `--text-muted`: they sit on the
accordion card, not on the photo (≥ 4.70:1 at 1440 px, ≥ 5.38:1 at 390 and 768 px); the earlier
4.0:1 was an artefact of a full-page screenshot.

---

## Typography

**Font stack:** `'IBM Plex Sans', 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif`

**Mono stack** (`--font-mono`): `'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace`

**Display stack** (`--font-display`): `'IBM Plex Sans Condensed', 'IBM Plex Sans', 'Segoe UI', Tahoma, sans-serif`

IBM Plex Sans is a humanist sans-serif designed by Mike Abbink for IBM. It provides optical warmth and clarity at UI sizes while remaining neutral enough for data-dense layouts. The variable font file covers weights 100–700 and normal/italic in two WOFF2 files (`latin-wght-normal.woff2`, `latin-wght-italic.woff2`), both served from `/vendor/ibm-plex-sans/`. The system font stack (Segoe UI, Tahoma, Verdana) is the fallback in case the font is unavailable.

**IBM Plex Mono** is the code face — same family, so code sets next to running text without a second typographic voice. Unlike Plex Sans it has **no variable font**, so it ships as three static latin cuts in `/vendor/ibm-plex-mono/`: `latin-400-normal.woff2` (code chips, hero texture), `latin-500-normal.woff2` (deck cover line), `latin-700-normal.woff2` (deck chapter numbers and kickers), about 15 KB each. Those are the weights the pages actually request — a page asking for a weight that is not shipped gets the nearest one, silently.

Until 2026-08-31 `--font-mono` named `'IBM Plex Mono'` without any file behind it, so every mono surface — the whole terminal look of the workshop deck included — fell through to whatever mono the viewing machine had. **A font name in a stack is a claim about a file, and CSS never checks it.** Anything that renames or removes a `@font-face` block belongs in the same commit as the stack that names it.

### The headline layer runs on IBM Plex Sans Condensed

**IBM Plex Sans Condensed**, weight 700, latin, ~19 KB in `/vendor/ibm-plex-sans-condensed/`, carries `h1`, `h2`, `.t-display`, `.t-h1`, `.t-h2` and `.section-title-lg`. Body copy stays IBM Plex Sans. **The hierarchy is built from width, not weight**, because weight runs out: the family stops at 700, so a heading cannot be made heavier than a bold sentence next to it. The narrow face gives the top of the scale a shape of its own instead.

`h3` and below stay IBM Plex Sans on purpose. That close to body size the condensed face reads as tighter, not as more important.

Two measurements shaped this, both taken on the rendered pages rather than read off the CSS:

- **32 headings were running at Bootstrap's default `font-weight: 500`** — they never got a weight of their own, and vendor CSS filled the gap. That, not a missing black cut, was the biggest single cause of a flat hierarchy. `css/tokens.css` now sets the system weight on `h1`/`h2`/`.section-title-lg`.
- **Nine hard-coded `font-weight: 800`/`900` declarations** asked for cuts no shipped file has (five in the workshop deck, two in the blog, one each in `404.html` and `wiki/index.html`). The browser caps silently, so the strongest step rendered identically to the second strongest. They now reference `--font-weight-black`. The `--font-weight-black: 700` correction of 2026-08-26 fixed the token and left these literals behind — **a token is only the single source of truth for the places that actually reference it.**

The one remaining `font-weight: 800` outside a `@font-face` block, in `apps/gta/index.html`, is real: that page vendors JetBrains Mono ExtraBold itself.

| Token | Value | Context |
|---|---|---|
| `--font-size-base` | `1rem` (16 px) | Body |
| `--font-size-sm` | `0.85rem` | Footer, CTA button |
| `--font-size-xs` | `0.75rem` | Nav subtitle |
| `--font-size-nav` | `0.9rem` | Nav links |
| `--font-size-lg` | `1.5rem` | Brand name (there is no `--font-size-brand`) |
| `--font-weight-medium` | `500` | Nav, subtitles |
| `--font-weight-semibold` | `600` | Brand, CTA |
| `--font-weight-bold` | `700` | `h1`/`h2`, `.t-h*`, hero CTA |
| `--font-weight-black` | `700` | Alias for bold — the family stops at 700, so this is not a heavier step |

**Letter spacing:**
- Brand name uses `-0.02em` (tight) — improves visual cohesion at large display sizes.
- Uppercase subtitles use `+0.05em` (wide) — reinforces the small-caps aesthetic without requiring a separate font variant.

**Fluid typography** (app-level, not a shared token): Hero headings use `clamp(2rem, 4.2vw, 3rem)` for smooth scaling between viewport sizes. Apply this pattern in new apps for display-size headings.

### Type helper classes

`css/tokens.css` ships twelve semantic helpers so a new page does not restyle
every heading from scratch. They are part of the base stylesheet, so any page
that loads `css/tokens.css` can use them — no extra `<link>`.

| Class | Role |
|---|---|
| `.t-display` | Hero display heading on a dark ground (white, `--tracking-display`) |
| `.t-h1` `.t-h2` `.t-h3` | Heading steps — `--font-size-xl`, `1.4rem`, `--font-size-md` |
| `.t-section-title` | Section title with icon slot (flex row, `--space-2` gap) |
| `.t-section-label` | Uppercase eyebrow label in `--fg-accent` |
| `.t-brand-name` `.t-brand-subtitle` | Brand lockup — name plus uppercase subtitle |
| `.t-lead` `.t-body` `.t-muted` | Body copy steps — lead paragraph, running text, secondary text |
| `.t-mono` | Inline code chip on a tinted brand-blue ground |

They lived in a separate `css/typography.css` until 2026-08-31, opt-in per page —
and no page ever opted in, which made every one of them inert. A helper that
needs a per-page `<link>` is a helper that gets forgotten, so they moved into the
stylesheet every page already loads.

### Measure (line length)

`--measure: 65ch` caps body copy in the two prose containers — `.page-wrapper`
(legal pages, contact, about) and `#content` (wiki handout, hosting comparison,
Markdown viewer). Past roughly 65 characters the eye stops finding the start of
the next line reliably; before 2026-09-02 the repo held no `ch` value at all and
paragraphs ran to the full container width — about 1320 px on the wide
`.page-wrapper` pages.

`max-width` only caps, so short paragraphs inside cards are unaffected. The one
exception is centred text: a narrower block inside `.text-center` would visibly
shift left, so those paragraphs opt out.

---

## Layout

Kein Seitenraster eigener Bauart: Spalten kommen aus Bootstrap 5.3 (`container`,
`container-fluid`, `row g-3`/`g-4`, `col-md-6`, `col-lg-8`/`col-lg-4`). Die eigenen Layout-Bausteine:

| Baustein | Datei | Maß |
|---|---|---|
| `.site-nav` (fest oben) | `css/nav.css` | Innenbreite max. 1200 px, Polster `1rem 3rem` (≤ 600 px: `1rem 1.5rem`); `body` bekommt `padding-top: 4.5rem` |
| `.page-wrapper` | `css/tokens.css` | Prosa-Seiten (Kontakt, Über mich, Rechtstexte): oben 80 px, ≤ 991.98 px `--space-5`; unten `--space-7` |
| `.hero-section` / `.hero-inner` | `css/hero.css` | Kopfzone von Startseite, Wiki, Projekte; Inhalt max. 900 px |
| `--measure` | `css/tokens.css` | Fließtext in `.page-wrapper` und `#content` auf 65 ch begrenzt |
| `.numbered-sections` | `css/tokens.css` | Zähler für `.section-header.numbered` (Startseite, Projekte) |

### Spacing

All spacing derives from a **4 px grid** formalized as seven named steps.

| Token | Value | px | Typical use |
|---|---|---|---|
| `--space-1` | `0.25rem` | 4 px | Micro gaps, separator margins |
| `--space-2` | `0.5rem` | 8 px | Hamburger bar gaps, inline icons |
| `--space-3` | `0.75rem` | 12 px | Section header padding, button padding |
| `--space-4` | `1rem` | 16 px | Base unit — nav padding, footer |
| `--space-5` | `1.5rem` | 24 px | Mobile nav, card inner |
| `--space-6` | `2rem` | 32 px | Section margins |
| `--space-7` | `3rem` | 48 px | Desktop nav link gap, footer top margin |

When choosing spacing in a new component, pick the nearest step. Avoid arbitrary values like `0.7rem` or `1.3rem` — they accumulate into an incoherent rhythm.

### Z-Index Scale

| Token | Value | Element |
|---|---|---|
| `--z-subnav` | `1025` | Fixed bars that deliberately sit below the navbar |
| `--z-nav` | `1030` | Fixed navbar |
| `--z-dropdown` | `1040` | Mobile nav dropdown |
| `--z-modal` | `1050` | Modal dialogs (reserved) |
| `--z-toast` | `1060` | Flash / toast notifications |

The base value `1030` matches Bootstrap's navbar z-index for compatibility. Each layer increments by 10 to leave room for sub-layers without collisions.

### CSS Architecture

#### Load order (every page)

| # | File | Purpose |
|---|---|---|
| 1 | `vendor/bootstrap/bootstrap.min.css` | Grid, utilities, base components |
| 2 | `vendor/fontawesome/css/all.min.css` | Icons |
| 3 | `css/tokens.css` | Design tokens, reset, base styles |
| 4 | `css/nav.css` | Navigation (desktop + mobile) |
| 5 | `css/footer.css` | Footer |
| 6 | Inline `<style>` | Page- or app-specific styles |

Before `</body>`:

| # | File | Purpose |
|---|---|---|
| 7 | `vendor/bootstrap/bootstrap.bundle.min.js` | Bootstrap + Popper.js |
| 8 | `js/components.js` | Nav & footer injection |
| 9 | Inline `<script>` | Page- or app-specific logic |

#### Token cascade

CSS custom properties inherit through the document. Tokens defined in `:root` are available everywhere. Page-level overrides go in a `<style>` block that re-declares `:root` variables — no specificity conflicts.

---

## Elevation & Depth

Four neutral levels map to four distinct UI layers:

| Token | Value | Layer |
|---|---|---|
| `--shadow-sm` | `0 1px 8px rgba(0,0,0,.04)` | Navbar — base chrome |
| `--shadow-md` | `0 4px 12px rgba(0,0,0,.06)` | Cards, panels, sections at rest; dropdowns |
| `--shadow-lg` | `0 8px 24px rgba(0,0,0,.08)` | The same surfaces on hover |
| `--shadow-xl` | `0 12px 32px rgba(0,0,0,.14)` | Floating over content — back-to-top, image hover |

Opacity values are deliberately low because the blue-tinted palette and light page background already provide depth cues; only `xl`, which has to read against a photo, goes past 0.08.

Three shadows sit outside the neutral scale because they carry meaning, not height:

| Token | Value | Meaning |
|---|---|---|
| `--shadow-focus-ring` | `0 0 0 3px rgba(91,139,214,.15)` | Focused form control |
| `--shadow-cta` | `0 4px 20px rgba(91,139,214,.25)` | Brand glow, resting accent |
| `--shadow-cta-hover` | `0 6px 20px rgba(91,139,214,.35)` | Brand glow, hovered CTA |
| `--shadow-polaroid` | two layers, see `css/tokens.css` | The tilted portrait card |

**Hover lift (deliberate deviation).** Unlike the shared Fauteck system, CTAs lift on hover:
`.site-nav-cta` by `translateY(-1px)` with `--shadow-cta-hover`, `.hero-cta` by `translateY(-2px)`
with `--shadow-xl`. Cards do not lift. Pressed state for all buttons and CTA links is
`translateY(1px)` (`css/tokens.css`, *Pressed State*). Each lift has its own
`prefers-reduced-motion` guard that sets `transform: none`.

**Rule:** a `box-shadow` declaration takes one of these tokens. A hand-written
`rgba()` value is how the repo ended up with five strengths for the same
hierarchy level. A surface that needs a shadow the scale does not have needs a
new token, not a local value.

---

## Shapes

| Token | Value | Use |
|---|---|---|
| `--border-color` | `#D4DCE8` | All borders and dividers |
| `--border-radius-card` | `10px` | Content cards |
| `--border-radius-button` | `6px` | CTA buttons |
| `--border-radius-pill` | `999px` | Badges, KPI chips |

Cards use a `1px solid var(--border-color)` border in addition to the translucent background. On a light ground a translucent panel has no edge of its own; the border supplies it.

Where code and token part ways: `index.html` and `404.html` set `--border-radius-card: 12px` for
the page; `.hero-cta` (`css/hero.css`), `.cta-btn` (`kontakt/index.html`) and the inline CTAs on
`ueber-mich/index.html` use a literal `8px`. The 6 px token covers `.site-nav-cta` and `.skip-link`; `.error-link` (404) and `.contact-link`
(Über mich) repeat `6px` as a literal. A second button radius would need its own token.

---

## Motion

| Token | Value | Use |
|---|---|---|
| `--transition-fast` | `0.2s ease` | Hover colors, opacity, hamburger bars |
| `--transition-medium` | `0.3s ease` | Reserved for layout transitions |

**Principle:** All interactive color changes use `--transition-fast`. No element should transition slower than `--transition-medium` — motion should feel snappy, not decorative.

**Reduced motion:** already handled globally. `css/tokens.css` sets, under
`prefers-reduced-motion: reduce`, `scroll-behavior: auto` and shortens every transition and
animation to `0.01ms`. Hover lifts additionally reset `transform` (`nav.css`, `hero.css`).
A new page that loads `tokens.css` needs no guard of its own; a new lift or animation needs one
that sets `transform: none`.

---

## Components

### Navigation (`css/nav.css` + `js/components.js`)

- **Desktop (> 968 px):** Fixed white navbar (`position: fixed`), `var(--shadow-sm)`, brand left, links right, CTA button.
- **Mobile (≤ 968 px):** Hamburger replaces links. Tap opens a full-width dropdown with `var(--shadow-md)`.
- **Active state:** Detected from `window.location.pathname` via regex. Active link receives class `active` and `aria-current="page"`, colour `--primary-strong`. On `/kontakt/` the CTA itself carries the mark (`.site-nav-cta.active`, `--secondary-color`).
- **Path resolution:** Each page declares `<html data-depth="N">`. `components.js` reads this to build correct relative paths for all navigation links.

> **Warning:** Changes to `navLinks` or `ctaLink` in `components.js` affect **all pages simultaneously**.

### Footer (`css/footer.css` + `js/components.js`)

- Background: `var(--secondary-color)`, text: `rgba(255,255,255,0.7)`.
- Links: Kontakt, Impressum, Datenschutz, AGB — all with dynamic path prefix.
- Font size: `0.85rem` (`font-size-sm`).

### Cards

Standard card pattern:

```css
.card {
  background: var(--bg-card);
  border: 1px solid var(--border-color);
  border-radius: var(--border-radius-card);
}
```

No `backdrop-filter` (see Philosophy, point 3). On mobile (≤ 991.98 px) the background shifts to `rgba(255, 255, 255, 0.96)` so text stays readable over the decorative ground.

### Section headers

```css
.section-header {
  border-left: 4px solid var(--primary-color);
  padding-left: var(--space-3);
}
```

The 4 px left border acts as a visual anchor. Apply to `<h2>` or `<h3>` elements introducing major content sections.

### CTA Button

```css
.site-nav-cta {
  background: var(--primary-strong);
  color: #fff;
  border-radius: var(--border-radius-button);
  padding: 0.45rem 1rem;
  font-size: 0.85rem;
  font-weight: 600;
  transition: transform var(--transition-fast),
              box-shadow var(--transition-fast),
              background-color var(--transition-fast);
}
.site-nav-cta:hover,
.site-nav-cta:focus-visible {
  background: var(--secondary-color);
  transform: translateY(-1px);
  box-shadow: var(--shadow-cta-hover);
}
```

Hover darkens the fill to `--secondary-color` and lifts the button by 1 px with the brand-tinted `--shadow-cta-hover` — not an opacity change. The lift is switched off under `prefers-reduced-motion`.

### Iconography

Font Awesome 6.4.2 Solid, loaded from `/vendor`. Every icon is decorative and
carries `aria-hidden="true"` — the label next to it is the accessible name.

**One meaning, one icon.** An icon that stands for two things teaches the reader
nothing; a label that shows two icons teaches them wrong. The wiki handout ran on
five different icons for the kicker "Lernpfad" until 2026-09-02.

Kicker icons in `wiki/index.html` — the kicker names the *category*, so the icon
belongs to the category, not to the individual section:

| Kicker | Icon |
|---|---|
| Lernpfad | `fa-route` |
| Praxisbereich | `fa-keyboard` |
| Vertiefung | `fa-magnifying-glass-plus` |
| Veröffentlichen | `fa-share-nodes` |
| Abschluss | `fa-bookmark` |

Reserved elsewhere:

| Icon | Reserved for |
|---|---|
| `fa-lightbulb` | Hint boxes (`.info-icon`) — nothing else |
| `fa-rocket` | "Start your own project" — the CTA and the open-ended project tile |
| `fa-chevron-right` | Collapsible section toggles |

Avoid the stock AI-assistant clichés (`fa-wand-magic-sparkles`, `fa-robot` as a
generic decoration). Name what the thing does instead.

### App-Specific Styles

Each app in `apps/` is a self-contained HTML file. Inline `<style>` blocks may:

1. **Override palette tokens** — e.g., `--bg-card: rgba(255,255,255,0.72)` for a more opaque look.
2. **Add app-specific rules** — game canvas styles, board layouts, score displays.
3. **Never** extract shared logic into `css/` — app styles stay in-file to preserve independence.

When an app introduces a distinct visual motif (e.g., a neon glow for a retro game), define it inline. If the same motif appears in three or more apps, it is a candidate for promotion to a shared token.

---

## Responsive Behavior

Drei gemessene Umschaltpunkte, alle als Literal in Media-Queries — CSS-Variablen gehen dort
nicht, deshalb gibt es **keine** `--bp-*`-Tokens.

| Breite | Wo | Verhalten |
|---|---|---|
| ≤ 968 px | `css/nav.css` | Desktop-Links weg, Hamburger (44 × 44 px) öffnet ein volles Dropdown mit `--shadow-md`; CTA steht im Dropdown |
| ≤ 991.98 px | `css/tokens.css`, `css/hero.css`, Seiten | Karten fast deckend (`rgba(255,255,255,0.96)`), `.page-wrapper` oben nur `--space-5`, Hero ohne runde Unterkante, Hintergrund nicht mehr `fixed` |
| ≤ 768 px | `css/hero.css` | `.hero-actions` stapeln die CTAs untereinander |
| ≤ 600 px | `css/nav.css` | Navbar- und Dropdown-Polster von 3 rem auf 1,5 rem |
| ≤ 576 / 575.98 px | Seiten (inline: Startseite, Kontakt, Projekte, Blog) | Seiteneigene Feinschliffe — kleinere Überschriften, engere Karten |

- **Touch-Ziele mindestens 44 px:** Hamburger, Footer-Links (`min-height: 44px` in `css/footer.css`), `.footer-contact-link`.
- **Spalten aus Bootstrap**, Basis immer `col-12` bzw. implizit einspaltig, Mehrspaltigkeit ab `md`/`lg`.
- Die Navigation schaltet bewusst früher (968 px) als die Karten (991.98 px): Vier Links plus CTA passen unter 968 px nicht mehr in eine Zeile neben die Marke.

### Breakpoints

| Name (front matter) | Media query | Effect |
|---|---|---|
| `mobile-sm` | `max-width: 600px` | Tighter nav inner padding on small phones |
| `hero-stack` | `max-width: 768px` | Hero actions stack |
| `mobile` | `max-width: 968px` | Hamburger replaces desktop links |
| `tablet` | `max-width: 991.98px` | Card background becomes denser |

These are names for documentation only — there are no `--bp-*` custom properties.

`991.98px` (Bootstrap's `lg` threshold − 0.02 px) is used instead of `992px` to prevent a 1 px flash on exactly-992 px viewports where both conditions would be briefly true simultaneously.

---

## Do's and Don'ts

### Farben

- **Do** Schrift in Markenblau und gefüllte Flächen unter weißer Schrift mit `--primary-strong` bauen; `--primary-color` nur für Linie, Rahmen, Icon, Fokusring, Verlauf.
- **Do** Signalfarben als Text nur über `--success-strong`, `--danger-strong`, `--warning-strong`, `--info-strong`.
- **Don't** `--text-muted` seitenweise überschreiben — der Token ist auf 4,93:1 abgestimmt.
- **Don't** `--text-muted` direkt auf den Foto-Grund (`content-bg`) setzen — dort fällt er auf unter 3,5:1; Text ohne Karte darunter nimmt `--text-primary` (a11y-004).
- **Don't** weiße Schrift auf einen Verlauf legen, der mit `--primary-color` oder heller beginnt; Kopfzonen-Verläufe starten bei `--primary-strong` (Startseite: `--gradient-hero-landing`).
- **Don't** Text über `opacity` dämpfen (vergangene Einträge, Trenner, Tags) — `opacity` drückt den Kontrast unter 4,5:1; gedämpft wird mit `--text-muted`.
- **Don't** Hex-Werte in Seiten-CSS schreiben, wenn ein Token existiert; fehlt einer, zuerst in `css/tokens.css` anlegen.

### Schrift

- **Do** `h1`/`h2` ohne eigenes `font-family` lassen — die Condensed-Schicht kommt aus `tokens.css`.
- **Do** die `.t-*`-Helfer nehmen statt Überschriften neu zu stylen.
- **Don't** `font-weight: 800/900` — die Familie endet bei 700 (`--font-weight-black` ist 700).
- **Don't** eine Schrift im Stack nennen, für die kein `@font-face` mit Datei in `/vendor` existiert.

### Fläche und Tiefe

- **Do** jeden `box-shadow` aus der Schatten-Skala nehmen.
- **Do** Karten als `.card` (Token-Hintergrund + Rahmen), ohne Hover-Lift.
- **Don't** `backdrop-filter` wieder einführen (gemessen wirkungslos, 2026-08-31 entfernt).
- **Don't** einen neuen Hover-Lift ohne `prefers-reduced-motion`-Wächter.

### Struktur

- **Do** Navigation und Footer nur über `js/components.js` (leere `<nav id="site-nav">`, `<footer id="site-footer">`, korrektes `data-depth`).
- **Don't** Spiel-/App-Logik nach `css/` oder `js/` ziehen — Apps bleiben eigenständig.

### Governance

| Rule | Rationale |
|---|---|
| All dependencies in `/vendor` — no CDN links | Eliminates external supply chain risk; works offline |
| No `innerHTML` with uncontrolled data | XSS prevention — use `textContent` or explicit DOM construction |
| External links require `rel="noopener"` | Prevents tab-napping via `window.opener` |
| No `console.log` or `alert` in production | Clean console is a quality signal |
| Validate HTML before merging | Malformed HTML causes silent rendering failures |
| Test on desktop + mobile before PR | Responsive failures are invisible in desktop-only review |

---

## Agent Prompt Guide

Kurzfassung für Coding-Agenten. Werte stehen in `css/tokens.css`, Begründungen oben; hier
steht nur, **welchen Baustein** man nimmt. Statische Seite ohne Build — „Baustein“ heißt hier
CSS-Klasse aus `css/` oder Einspeisung durch `js/components.js`.

### Bausteine statt eigener Optik

| Wenn du … baust | nimm | nicht |
|---|---|---|
| eine neue Seite | Kopf wie `impressum.html`: CSP-Zeile, `vendor/bootstrap`, `vendor/fontawesome`, `css/tokens.css`, `nav.css`, `footer.css`; `<html data-depth="N">` | eigene Navigation, CDN-Links |
| Navigation und Footer | leeres `<nav id="site-nav">` und `<footer id="site-footer">` + `js/components.js` | eigenes Nav-/Footer-Markup |
| eine Kopfzone mit Verlauf | `.hero-section` > `.hero-inner` > `h1`, `p`, `.hero-actions` (`css/hero.css`) | eigenen Verlauf mit weißer Schrift auf hellem Blau |
| den Haupt-Call-to-Action | `.hero-cta` im Hero, sonst den Nav-CTA aus `components.js` | gefülltes `--primary-color` mit weißer Schrift |
| eine Karte | `.card` (Bootstrap + `tokens.css`) | `div` mit eigenem Schatten, `backdrop-filter` |
| einen Abschnittskopf | `.section-header`; nummeriert: `.numbered-sections` > `.section-header.numbered` mit `.section-eyebrow` + `.section-title-lg` | `h2` mit eigenem Rand/Zähler |
| Überschriften und Text | `h1`/`h2` bzw. `.t-h1` … `.t-h3`, `.t-lead`, `.t-body`, `.t-muted`, `.t-section-label`, `.t-mono` | eigenes `font-family`/`font-weight` |
| Fließtext-Seiten | `<main class="page-wrapper">` (setzt `--measure`) | Text über volle Containerbreite |
| Spalten | Bootstrap `row`/`col-md-6`/`col-lg-8` | eigenes Grid mit festen Breiten |
| Text in Markenblau / auf Blau | `--primary-strong` bzw. `--fg-accent` | `--primary-color` |
| einen Icon | Font Awesome 6.4.2 Solid mit `aria-hidden="true"`, Belegung laut *Iconography* | `fa-robot`, `fa-wand-magic-sparkles`, Emoji |

### Regeln in einem Satz

1. **Nur Tokens aus `css/tokens.css`** — fehlt einer, zuerst dort anlegen; keine zweite Werteliste (auch das Workshop-Deck lädt `tokens.css`).
2. **Markenblau ist Grafik, `--primary-strong` ist Schrift** — Text 4,5:1, Grafik 3:1, gerechnet gegen Weiß und `--bg-page`.
3. **Eine Blau-Familie, eine Schriftfamilie:** IBM Plex Sans, Condensed für `h1`/`h2`, Mono für Code.
4. **Schatten nur aus der Skala**, Lift nur auf CTAs und immer mit `prefers-reduced-motion`-Wächter.
5. **Kein Dunkelmodus, kein `backdrop-filter`, kein CDN** — alles aus `/vendor`.
6. **Navigation und Footer kommen aus `js/components.js`**, gesteuert über `data-depth`.
7. **Umschaltpunkte:** 968 px Navigation, 991.98 px Karten/Hero, 768 px Hero-Aktionen; Touch-Ziele 44 px.
8. **Texte deutsch in Du-Form**, Seitentexte nur auf Auftrag ändern.

### Prompt-Bausteine

> *„Baue die Seite mit dem Kopf von `impressum.html`, Inhalt in `.page-wrapper` und `.card`, Abschnitte mit `.section-header`; nur Tokens aus `css/tokens.css`, Markenblau als Text nur über `--primary-strong`.“*

> *„Neue Kopfzone: `.hero-section` mit `.hero-inner`, ein `.hero-cta`, kein eigener Verlauf; prüfe in der Design-Vorschau, ob Weiß auf dem Verlauf mindestens 4,5:1 erreicht.“*

> *„Wenn dir eine Farbe oder ein Schatten fehlt, schlage einen Token für `css/tokens.css` vor statt einen Hex- oder rgba-Wert in die Seite zu schreiben.“*

### Sichtprüfung

```bash
python scripts/design_vorschau.py      # schreibt _vorschau/design.html
python -m http.server 8000             # aus dem Repo-Wurzelordner
# → http://localhost:8000/_vorschau/design.html
```

Die Vorschau zeigt alle Farb-, Verlaufs-, Abstands-, Radius- und Schatten-Tokens, die Typo-Helfer,
Hero, Nav-CTA, Nav-Links, Karte, Abschnittskopf sowie die echte Navigation und den Footer — aus der
echten CSS, Werte zur Laufzeit per `getComputedStyle`, Kontrast je Farbe gegen Weiß und `--bg-page`
mitgerechnet. Nur hell, weil es keinen Dunkelmodus gibt. Über http statt `file://`, weil Chromium
Schriften von `file://` blockiert. `_vorschau/` steht in `.gitignore`: GitHub Pages liefert `main`
ab Wurzel aus, eine eingecheckte Vorschau wäre öffentlich.

---

*Maintained alongside `CLAUDE.md`. Update both when design decisions change.*
