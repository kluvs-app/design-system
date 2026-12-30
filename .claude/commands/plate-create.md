---
description: Create a Member Card plate — three ideas, drafts shown inside both cards, edits, export, docs and mock — using the illustrations MCP. Pass a name or an idea (e.g. "paper ship"). Stops for the user's pick at every step; commits only on their go.
---

# Plate Create

Drives `docs/illustrations.md` § Member Card plates for one plate. That spec owns every rule
(scene, books, composition, accent, crops, exclusive plates) and the locked prompt; this command
restates none of them. Read that section in full, and look at the existing plates in
`assets/illustrations/plate-*.png`, before step 1.

Paths:

- DS = `/Users/ivangarzab/Git/KLUVS/design-system`
- DRAFTS = `/Users/ivangarzab/Git/KLUVS/temp/illustrations` (never committed)
- PY = `DRAFTS/.venv/bin/python` (if missing: `python3 -m venv DRAFTS/.venv && DRAFTS/.venv/bin/pip -q install pillow numpy`)

The user picks from images inside the cards, not from descriptions or bare drawings. One step at
a time, and every time you show something, say what to look at.

## Arguments

The raw input is: `$ARGUMENTS`

A plate name or an idea. If empty, ask what the user has in mind, and offer two or three ideas.

## Step 0 — Preconditions

1. `mcp__illustrations__generate_concepts` must be available and accept `plate`. If not, point to
   `ai-tooling/mcp-illustrations/README.md` § Setup and stop.
2. Check the branch and `git -C DS status --short`. If there is unrelated work, or the branch
   doesn't match, say so and ask. Don't stash or switch for the user.

## Step 1 — Three ideas

Propose three versions in chat, each as: a name, the scene in a sentence or two, and the detail
that gets the accent. Before proposing, compare with the plates already in the spec's table: a new
one needs a different subject, a different use of books and a different accent. Say which you
would pick and why. Wait for the user's go.

## Step 2 — Drafts

Call `generate_concepts` with `screen: plate-<name>`, `plate: true` and the three ideas. The server
adds the style, composition and "never appears" rules. In each scene:

- State the focal detail once and say what stays plain ("the other three are cream").
- Rule out what the drawing tends to add: "No lanterns and no lit windows."
- The locked prompt forbids hexagons. If the scene is built from them, say it needs them.

If a draft fails on the network, generate that one again.

## Step 3 — Review inside the cards

    PY DS/scripts/export-plate.py --review plate-<name> "A · <label>=<draft>" "B · <label>=<draft>" "C · <label>=<draft>"

`open` the page it prints, and look at it yourself first (headless Chrome screenshot). Check each
draft for:

- **The accent under the label:** still visible with a long name and a book, in both cards?
- **The portrait slice:** is the subject whole, and does it still read without the left half?
- **The book idea:** does it survive when the label covers the lower part?
- **The drawing:** a dark border around it, people, more than one accent, impossible shapes.
- **The set:** too close to an existing plate?

Tell the user what works and what doesn't in each, which you would pick, and what you would fix.

## Step 4 — Edits (repeat as needed)

Call `edit_draft` on the chosen draft without `aspect`, so it stays landscape. One change per call,
ending with what must stay exactly the same. Check the result against the draft: a removed object
sometimes stays behind in another color. Show it with `--review`, before and after side by side.

Common fixes: a border ("extend the carved lines so they run off all four edges"), or an accent
the label hides (move it to the upper right).

Stop when the user locks one in. A chosen drawing isn't redrawn later.

## Step 5 — Export

1. Ask whether the plate is for everyone or exclusive, unless it's already clear. If exclusive,
   remind the user that everything in this repo is visible to anyone who can see the repo.
2. Copy the chosen draft, as is, to `DS/assets/illustrations/source/plate-<name>.<ext>`.
3. Run `PY DS/scripts/export-plate.py <source> plate-<name>` and look at the PNG: four inks, smooth
   lines, and the accent still there.

## Step 6 — Docs and mock

1. Add a row to the plate table in `docs/illustrations.md`, marked `(exclusive)` if it is.
2. Add the file under `CHANGELOG.md` `[Unreleased]`. Don't bump `VERSION`.
3. For a plate for everyone, add it to `ART` in `preview/screens-member-card.html` and give it to a
   member in `CARDS`. Open the page with a new `?v=`, because the browser keeps the old one.

## Step 7 — Commit

Show what changed and wait for the user's go. Then commit the PNG, its source, the docs, the
changelog and the mock: `feat(member-card): add the <name> plate`. Push and open a PR only if the
user asks. Never merge it.
