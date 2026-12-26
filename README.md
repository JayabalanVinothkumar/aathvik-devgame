# VJ Code Corner

Three kinds of coding puzzles for about 10 years and up. The start screen is an island map. Juno the otter walks to each of 10 places, and each place opens a group of levels.

| Theme | Page | What it teaches |
| --- | --- | --- |
| Paint Boat | `boat.html` | Programs: angles, loops, variables, if/else, own blocks |
| Logic Lights | `logic.html` | Circuits: AND, OR, NOT, XOR, truth tables, adding |
| Secret Codes | `codes.html` | Data: binary, pictures, compression, ciphers, error finding |

- `index.html` is the map: one file with all artwork, music and voice clips inside. Its places are in `STOPS`, its spoken lines in `LINES` (text) and `CLIPS` (mp3 as base64). A game page opens inside the map with `?g=6-10`, which limits it to those levels. `kit.js` and `kit.css` are shared by the logic and codes pages. `boat.html` stands alone.
- No libraries, accounts, ads or tracking. Progress stays in the browser on the device.
- `manifest.webmanifest`, `sw.js` and `icons/` make it installable and playable offline. New files must be added to `FILES` in `sw.js`, and the number in `CACHE` raised.
- To add a place: add an entry to `STOPS`, a drawing to `ART`, a point to `ROAD`, and a line and clip under the same id.
- The voice clips were generated with the open Kokoro-82M model (Apache 2.0). No model or speech service runs in the app.
