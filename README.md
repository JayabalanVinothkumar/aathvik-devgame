# VJ Code Corner

Twelve kinds of coding puzzles for about 10 years and up. The start screen is a map of three islands, a sunny one, a snowy one and a desert, joined by bridges. Juno the otter walks to each of 23 places. A place opens a trail of stepping stones, one for each level, and finishing it wins a prize for Juno's camp.

| Theme | Page | What it teaches |
| --- | --- | --- |
| Paint Boat | `boat.html` | Programs: angles, loops, variables, if/else, own blocks, repairing broken programs |
| Logic Lights | `logic.html` | Circuits: AND, OR, NOT, XOR, truth tables, adding, NAND, finding out what an unknown circuit does |
| Secret Codes | `codes.html` | Data: binary, pictures, compression, ciphers, error finding, code trees, colours |
| Penguin Rules | `penguin.html` | One set of rules for many boards, and a robot with a memory (two hats) |
| Crate Yard | `crates.html` | Algorithms: binary search, sorting, stacks, packing, sorting networks |
| Igloo Routes | `routes.html` | Networks: shortest way, cheapest net, one-stroke tours, colouring, planning |
| Beat the Fox | `fox.html` | Winning strategies against a player who never makes a mistake |
| Mirror Pyramid | `mirrors.html` | Light rays: tracing, working backwards, constraints, mixing colours |
| Carpet Market | `carpets.html` | Cellular automata: applying, finding, debugging and reversing a rule |
| Drum Tent | `drums.html` | Short programs that play a rhythm: nested loops, functions, recursion, two at once |
| Old Oasis | `oasis.html` | Planning: water jugs, river crossing, towers, a boat jam |
| House of Wisdom | `wisdom.html` | How a robot learns: decision trees, good questions, nearest neighbour, a neuron, wrong data, next words |

- `index.html` is the map, the level trails and Juno's camp with music and voice clips inside. Its pictures are in `art/map/`. It is built from `src/index.src.html` by `src/build.py`, so edit the source and not the built file.
- The pictures are 3D scenes, modelled in code and rendered with Blender. `src/stage.py` has the light, the materials and the camera, `src/models.py` the places, pieces and prizes, `src/land.py` the three islands, `src/desert.py` the desert places, `src/sky.py` the sky and clouds. Surfaces, plants, rocks and the sky are real-world scans from [Poly Haven](https://polyhaven.com) (CC0, free for any use without credit).
- To render: `pip install bpy pillow numpy scipy shapely`, `python src/fetch.py` (downloads the scans), `python src/sky.py`, then `python src/stage.py harbour island0`. `Q=0.1` in front makes a quick test picture. `python src/build.py` (needs all pictures) writes `art/`, `icons/`, `index.html` and the list of pictures in `sw.js`.
- A game page opens inside the map with `?g=6-10&l=7`, which limits it to those levels and starts at level 7. `toy.css` is the shared look of the game pages.
- No libraries, accounts, ads or tracking. Progress stays in the browser on the device.
- `manifest.webmanifest`, `sw.js` and `icons/` make it installable and playable offline. New files must be added to `FILES` in `sw.js`, and the number in `CACHE` raised.
- `kit.js` and `kit.css` are shared by all games except Paint Boat. `Rounds` in `kit.js` runs the games whose levels have several rounds. The repair levels of Paint Boat come after the studio in its list, so that saved progress keeps its level numbers. New levels always go at the end of a list.
- To add a place: add an entry to `STOPS`, a point to `ROAD` (in the source and in `models.py`), two models (the landmark and its prize), and a line and clip under the same id.
- The voice clips were generated with the open Kokoro-82M model (Apache 2.0). No model or speech service runs in the app.
