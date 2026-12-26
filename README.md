# Paint Boat

A block coding game for about 10 years and up. Program a boat with blocks, and it paints your pattern on the sea.
18 levels go from sequences and angles through loops, nested loops, a variable, if/else and your own block, plus a free studio.

- `index.html` is the whole game. No libraries, accounts, ads or tracking.
- `manifest.webmanifest`, `sw.js` and `icons/` make it installable and playable offline.
- Progress stays in the browser on the device.
- To add a level, add an entry to `LEVELS` (its `sol` draws the target and sets the 3 star count) and its name, goal and hint to `lv` in each language in `TXT`.
