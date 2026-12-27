# VJ Code Corner

Six kinds of coding puzzles for about 10 years and up. The start screen is a map of two islands, a sunny one and a snowy one behind the bridge. Juno the otter walks to each of 17 places. A place opens a trail of stepping stones, one for each level, and finishing it wins a prize for Juno's camp.

| Theme | Page | What it teaches |
| --- | --- | --- |
| Paint Boat | `boat.html` | Programs: angles, loops, variables, if/else, own blocks, repairing broken programs |
| Logic Lights | `logic.html` | Circuits: AND, OR, NOT, XOR, truth tables, adding, NAND, finding out what an unknown circuit does |
| Secret Codes | `codes.html` | Data: binary, pictures, compression, ciphers, error finding, code trees, colours |
| Penguin Rules | `penguin.html` | One set of rules for many boards, and a robot with a memory (two hats) |
| Crate Yard | `crates.html` | Algorithms: binary search, sorting, stacks, packing, sorting networks |
| Igloo Routes | `routes.html` | Networks: shortest way, cheapest net, one-stroke tours, colouring, planning |

- `index.html` is the map, the level trails and Juno's camp in one file, with pictures, music and voice clips inside. It is built from `src/index.src.html` by `src/build.py`, so edit the source and not the built file.
- `src/toys.py` and `src/models.py` hold every wooden toy, modelled in code. `pip install bpy pillow shapely`, then `python src/toys.py harbour` renders one picture to `src/out/`, and `python src/build.py` (needs all pictures) puts them into `index.html`, `art/` and `icons/`.
- A game page opens inside the map with `?g=6-10&l=7`, which limits it to those levels and starts at level 7. `toy.css` is the shared wooden look of the game pages.
- No libraries, accounts, ads or tracking. Progress stays in the browser on the device.
- `manifest.webmanifest`, `sw.js` and `icons/` make it installable and playable offline. New files must be added to `FILES` in `sw.js`, and the number in `CACHE` raised.
- `kit.js` and `kit.css` are shared by all games except Paint Boat. The repair levels of Paint Boat come after the studio in its list, so that saved progress keeps its level numbers. New levels always go at the end of a list.
- To add a place: add an entry to `STOPS`, a point to `ROAD` (in the source and in `models.py`), two models (the landmark and its prize), and a line and clip under the same id.
- The voice clips were generated with the open Kokoro-82M model (Apache 2.0). No model or speech service runs in the app.
