# Design

Every screen a platform shows looks and behaves like one product. This applies to an operator's desk, a customer's portal and a page a daemon serves.

Two sources, four generated files, one generator:

| File | What it is |
|---|---|
| `tokens.json` | Colours, type, sizes and motion in the [DTCG 2025.10](https://www.designtokens.org/tr/2025.10/format/) format. Light values are in `$value`, dark and more-contrast values in `$extensions`. |
| `icons.json` | The stack's icons as paths on a 20-unit grid, and the icon for each status. |
| `stack.css` | Generated. The tokens as CSS, with Tailwind's theme and a base layer. Every platform copies it. |
| `Icon.tsx` | Generated. The icons as one React component. Every desk and portal copies it. |
| `icons.svg` | Generated. The icons as a sprite, for a daemon's own pages. |
| `preview.html` | Generated. Every token and icon, light and dark side by side. Open it in a browser. |
| `build.py` | The generator, with no dependencies. `just design` runs it. |

CI runs `python3 design/build.py --check`. It fails if a generated file is stale, if a text colour misses 4.5:1 in light or dark or 7:1 under "more contrast", or if a chart colour misses 3:1.

## Build with

- **Every desk and portal:** React 19, TypeScript, Vite, Tailwind 4, `react-aria-components` for interactive widgets, and uPlot for charts. Nothing else, and no icon library.
- **A page a daemon serves itself** (a status page, a receipt, a check-out step): server-rendered HTML with plain `stack.css`, no build step, and no script it cannot do without.

## Use it

Copy the generated files into the platform unchanged. Their first line carries a stamp of the sources they came from. To update, copy them again.

| The page is built with | Do this |
|---|---|
| A desk or portal | `@import "tailwindcss";` then `@import "./stack.css";`. `bg-surface`, `text-text-2`, `text-title2`, `rounded-control`, `bg-chart-2` and the rest then exist. Icons come from `Icon.tsx`. |
| A daemon's own page | Serve `stack.css` and `icons.svg` as files, or `include_str!` them. No build step and no script. |
| A kit embedded in another site's page | `tokens.css` instead of `stack.css`: the tokens without base styles, so the host page keeps its own type and colours. |

Exclude the copies from the formatter, or the copy is no longer the file it claims to be. Lint for classes without a token: Tailwind drops an unknown class silently, so a removed token leaves a black line instead of an error. axe does not look into a sandboxed frame; open each served page in the browser check itself and fail on any refused request.

A platform may add its own tokens in its own file: map layers or a domain colour. It never redefines a stack token and never writes a raw colour, size or duration in a component.

## Principles

1. **Facts first, chrome quiet.** The first paint answers the question the person came with. Chrome is grey; only the facts carry colour.
2. **The screen decides nothing.** Every figure comes from the service that computed it. The service's reason is one step away ("Warum?"); the screen never repeats the reasoning.
3. **Colour means state.** There is one accent, and the four status colours mean only their state. Nothing is coloured for decoration.
4. **The keyboard is the fast path.** Every action works without a pointer, and every pointer target is at least 24 px.
5. **Calm under load.** A busy day shows more rows, not more noise. There are no badges counting up, no confetti and no modal for reading.

## Behaviour

- **Undo, not "are you sure?".** A reversible action happens at once and offers "Rückgängig" for 10 seconds. Only what leaves the house asks first: a message to a market partner, a payment, a publication. The question then shows what goes out, the message itself, never "Bist du sicher?".
- **The URL is the state.** Filters, sort, selection and the open tab live in the URL. Back works, a reload loses nothing, and every view can be sent as a link.
- **Fast is a feature.** Feedback within 100 ms, every interaction under 200 ms (INP). A list of 10,000 rows scrolls smoothly, because it is virtualised. Moving between views uses a view transition, which `stack.css` turns off under reduced motion.

## Layout

- **Shell:** a rail on the leading edge (232 px, a sheet below 768 px) and a top bar (52 px) with the place, search and the user.
- **Reading page:** documents, settings and a customer page. 720 px wide, running text at most 68 characters a line (`.measure`).
- **Work page:** list and detail. The list is 340 px, the detail takes the rest, and an optional inspector is 288 px. Selection survives a reload, because it lives in the URL.
- Everything reflows to 320 px without horizontal scrolling, except tables and maps, which scroll inside their own box.

## Type

- System fonts only (`--font-sans`). Mono (`--font-mono`) is only for raw protocol text: EDIFACT segments, XML, config paths. Never use it for an ID or a number.
- Use the ramp only: `large-title` 26, `title1` 22, `title2` 17, `title3` 15, `headline` 13 semibold, `body` 13, `callout` 12, `caption` 11.
- Use only Regular and Semibold. No all-caps, no letter-spacing, sentence case everywhere.
- Every figure is in tabular numerals. The base layer sets this for tables, `<data>`, `<time>`, `<output>` and `.num`.

## Status

Status is always the word, an icon and the tint together, never colour alone. The tint is status text on its `-fill`.

| Token | Means | Example |
|---|---|---|
| `critical` | refused, failed, overdue | "Abgelehnt", "Frist überschritten" |
| `soon` | a deadline is near; nothing else | "Fällig in 2 Std." |
| `done` | accepted, delivered, settled | "Bestätigt" |
| `info` | in progress, waiting on someone | "Wartet auf Netzbetreiber" |

A state without one of these words stays grey text.

## Icons

- One set for the whole stack, drawn on a 20-unit grid with a 1.5 stroke and round caps. `preview.html` shows all of them.
- `<Icon name="check" />` is decorative and hidden from screen readers. An icon that stands alone gets a label from the catalogue: `<Icon name="close" label={t("schliessen")} />`.
- Each status has its icon, fixed in `STATUS_ICON`: `critical` warn, `soon` clock, `done` check, `info` info.
- A missing icon is drawn on the same grid and added to `icons.json`, never taken from a library.

## Charts

- uPlot, in the stack's colours. Series take `chart-1` to `chart-6` in order. A seventh series means a different chart: small multiples, or the top five and "the rest" in `chart-6`.
- Status colours mark status only: a limit line in `critical`, a deadline in `soon`.
- Every axis names its unit. The tooltip shows the exact value through the platform's format module.
- Every chart has a text alternative: a one-line summary as its `aria-label` ("Last heute: Spitze 4,2 MW um 18:15"), and the data as a table one step away.

## What a model wrote

Text a model wrote carries a 2 px `--ai` rule on its leading edge, a sparkle icon, and a line naming the model and stating that a person has not yet checked it ("Vorschlag, nicht geprüft"). The text itself stays `--text`. A model's proposal is never sent, booked or published until a person confirms it in one step that shows what will happen.

## Words

- Address the person as "du". Buttons start with a verb and name the result: "Rechnung senden", never "OK" or "Absenden".
- German is the source language, and English is typed against the same keys. Every word comes from the catalogue, none from a component. The market's own terms (Marktlokation, APERAK, Bilanzkreis) stay German in English too.
- An error says what happened, why, and what to do next, and it keeps what the person typed. No "Bitte", no exclamation marks, no blame.

## Numbers, dates, money

- One format module per platform formats every number, date and amount. Components never call `toFixed`, `Number(` or `parseFloat(` on a value from the API.
- Money and energy arrive as decimal strings and are shown in de-DE: `1.234,56 €`, `12,5 kWh`, with a thin space before the unit.
- Show dates as `16.12.2026` and times in Europe/Berlin. Name the zone where daylight saving makes an hour ambiguous. A relative time ("vor 5 Min.") is used only under a day, with the exact time on hover.
- A value that may be stale shows its age: "Stand 14:02".

## Keyboard

| Keys | Does |
|---|---|
| ↑ ↓ | move in a list |
| ↵ | open |
| esc | close or step back |
| / | search |
| ⌘K / Ctrl K | the command palette: every action, by name |
| g then a letter | go to an area |
| ? | list the keys of this view |

The focus ring (3 px, the full accent, 2 px offset) is never hidden. The body size sits on `body`, never on
`html`, so `rem` stays the reader's own browser size.

## States

Every view is designed in four states before it ships:

- **Empty:** what will appear here, and the one action that makes it appear.
- **Loading:** nothing for the first 300 ms, then a skeleton in the content's shape. Never a spinner over a whole page.
- **Error:** what failed, why, and the next step. The rest of the page keeps working.
- **Partial:** what arrived is shown, and what is missing is named.

## Access

- WCAG 2.2 AA, checked in tests with axe on every route, with zero violations allowed. Pages for consumers also meet EN 301 549, the standard behind the BFSG.
- **Every control has an accessible name.** A visible label comes first: `<label>`, or the button's own text. An icon-only button, a map control or a chart gets an `aria-label`, written in the catalogue like every other word, in both languages. The name contains the visible text, so "Senden" is spoken as "Senden", never as "Submit form" (WCAG 2.5.3). Icons next to a word are `aria-hidden`. Each page has a `<main>`, a `<nav>` for the rail and one `<h1>`. A status that changes without a click is announced through an `aria-live="polite"` region; a refusal uses `role="alert"`.
- React desks build interactive widgets on `react-aria-components`. Server pages use native elements and work without script.
- The page follows the system's colour scheme, contrast, reduced motion and reduced transparency. `stack.css` handles all four, and `data-theme="light|dark"` overrides the colour scheme.
- Motion lasts 120 ms for a fade and 240 ms for a move, eased out. It only shows where something went.

## For the people who build it

- **The preview:** open `design/preview.html` to see every token and icon in light and dark before changing one.
- **Modern CSS, already on:** balanced headings, pretty paragraphs, native controls in the accent, a stable scrollbar gutter, view transitions, and print without the rail. They come from `stack.css`; nothing to add.
- **A gallery:** `/dev/gallery`, or the platform's equivalent, shows every component in every state, in light, dark and more-contrast. Review a change there first.
- **A lint:** CI fails on a raw colour (`#…`, `rgb(`), a raw duration or an off-ramp font size outside the platform's tokens file, and on a hard-coded `aria-label` string that does not come from the catalogue.
- **Screenshots:** invented data, a fixed clock, 1440×900, light and dark, the same every run.
- **Changing a token or an icon:** edit `tokens.json` or `icons.json`, run `just design`, and commit the source with the generated files. Platforms pick it up with their next copy.
