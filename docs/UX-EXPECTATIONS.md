# Research first: UI that has existed for decades

**Rule (Kevin, 2026-11-07).** Before implementing any UI control that has existed on this platform for decades — a list, a grid, a context
menu, a file dialog, a selection model — research how it has worked and *when it settled*, then implement the convention, not an opinion.
Thirty-plus years of muscle memory is the acceptance criteria, and it is free to look up.

This exists because we keep rediscovering conventions the hard way: a right click that offered folder verbs on a picture, Enter that opened the
hovered item while Space did nothing, no arrow-key selection or shift-extend, sort rows painted so dim they read as disabled, and Print acting on
whatever tile had moved under the cursor.

## What "the convention" means for a list of pictures or folders (working checklist)

| behaviour | the expectation a person brings |
|---|---|
| selection | click selects one; Ctrl+click toggles; Shift+click extends from an anchor; a click on empty space clears |
| keyboard | arrows move the selection; Shift+arrows extend; Ctrl+arrows move focus without changing the set; Home/End; PageUp/PageDown; type-ahead jumps |
| open | double click opens; Enter and Space open the focused item; Space never scrolls when the list has focus |
| context menu | right click selects what was clicked (unless already selected), then offers verbs for *that kind of thing* only; Shift+F10 / menu key opens it for the keyboard selection |
| focus | the focused item is visible, and it is distinguishable from the selected items |
| sorting | the current sort is *marked*; it is never a dimmer colour on the others (contrast is not state) |
| scroll | selection by keyboard scrolls the item into view; scroll position survives a refresh |
| rename | F2 edits in place; Enter commits; Esc reverts |
| drag | drag moves/copies; a drop target is highlighted; the *target* keeps its name when merging |
| state | "busy" and "disabled" look different, and neither is only a colour |

## Background worth knowing (to verify, not to assume)

- The Windows **list view** control (`SysListView32`, common controls, 1993-95) fixed most of the above: selection modes, extend, type-ahead,
  keyboard navigation, and icons versus details versus thumbnails were all variants of one control.
- **Explorer's thumbnail view** replaced icon view in 2001 (XP) and gained proper thumbnail caching later; the *breadcrumb* address bar arrived
  in 2006-09 and remains the model for "where am I" navigation.
- The **file dialog** (GetOpenFileName → IFileDialog) is where a person's expectations for "pick a folder" come from: multi-column, keyboard
  driven, an edit box, and a limited MRU.
- None of this needs re-deriving per feature: the checklist above is the gap list to test against, and the scan can date individual behaviours
  when a decision depends on it.

## Where this goes

- A UI task's acceptance should quote the row(s) of the checklist it implements, so "it works like Windows" is a test and not a vibe.
- When a behaviour is contested, the daily scan (`docs/PARALLEL-WORKERS.md` conventions) is the place to date it before coding.
