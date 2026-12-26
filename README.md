# Code Tree

Three kinds of coding puzzles for about 10 years and up. The start screen is a tree with one branch per theme, and each solved level grows a fruit.

| Theme | Page | What it teaches |
| --- | --- | --- |
| Paint Boat | `boat.html` | Programs: angles, loops, variables, if/else, own blocks |
| Logic Lights | `logic.html` | Circuits: AND, OR, NOT, XOR, truth tables, adding |
| Secret Codes | `codes.html` | Data: binary, pictures, compression, ciphers, error finding |

- `index.html` is the tree. `kit.js` and `kit.css` are shared by the logic and codes pages. `boat.html` stands alone.
- No libraries, accounts, ads or tracking. Progress stays in the browser on the device.
- `manifest.webmanifest`, `sw.js` and `icons/` make it installable and playable offline. New files must be added to `FILES` in `sw.js`, and the number in `CACHE` raised.
- To add a theme: add an entry to `THEMES` in `index.html` and a page for it.
