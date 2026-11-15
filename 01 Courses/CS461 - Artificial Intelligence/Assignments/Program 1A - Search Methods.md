---
type: assignment
course: CS461
due: 2026-10-18T23:59
points: 100
status: in-progress
language: C#
---
# Program 1A — Randomized 2D Path Search + Visualizer
*Due Sun Oct 18, 2026 11:59pm (moved from Sat 10/17) · 100 pts · unlimited attempts* · [[CS461 - Artificial Intelligence]]

> [!info] How I'm working on this
> I write the code myself first, then bring progress to Claude for feedback. This note logs decisions, feedback, and open questions as we go.

## What it has to do
- **Parameters (user input):** grid size N (default 15×15), sparsity/obstacle ratio, start & goal (manual or random; optional center/edge placement). If CLI input → *save the user's input somewhere*. A GUI parameter window will be required in a later part.
- **Grid:** random 2D grid, obstacles block cells (~20–30%), 4-way connectivity (N/S/E/W). Nodes = open cells, edges = open neighbors.
- **Agent:** sees only its current cell + 4 neighbors; can't enter obstacles; moves Up/Down/Left/Right.
- **Search:** uninformed only — BFS and/or DFS.
- **Output — two separate windows/panels:**
  - **A) 2D map** — obstacles, start, goal, current agent position; redrawn every step.
  - **B) Search tree** — inverted, rooted at start, children added as nodes are discovered/expanded; animated; can show only local layers for big searches.
- **When done:** highlight the start→goal path in *both* views. Handle **unsolvable** mazes. Optional: path length + states expanded.
- **Code:** modular (search, grid, drawing, tree) — will be reused in later parts.

## Deliverables
- [ ] `.zip` of the project (not just a repo link)
- [ ] Panopto video, **3–5 min** (hard cap 6 — −5 pts per 30s over). Speak over a live run; cover libraries, BFS vs DFS differences, challenges, and how the path found is the "best" route.

## Rubric
| Criteria | Pts |
|---|---|
| Grid generation (random + sparsity) | 20 |
| Agent constraints (legal moves, no obstacles) | 20 |
| Search algorithm (correct BFS/DFS) | 25 |
| Tree visualization (step-by-step expansion) | 25 |
| Code quality + comments + narrated video | 10 |

## Decisions
- **Language:** C# (2026-10-04)
- **UI framework:** WPF (.NET 10) — repo: `GitHub/CS461Program1`
- **Grid data structure:** `Tile` objects + shared `Connection` edges (open/closed). Obstacles = closed edges (walls between cells), i.e. sparsity by *pruning edges*. Edges built once using a checkerboard trick (only odd-parity tiles create connections).
- **Search(es) implemented:** *TBD*

## Milestones
- [x] Project set up, UI framework chosen
- [ ] Grid generation from parameters (size, sparsity, start/goal) — *carving ✅, seed ✅, start/goal ✅ (10/17); sparsity left*
- [x] Map window draws grid — sprites per tile via `[Flags] TileState` (10/15)
- [ ] Neighbor/successor function (4-way, respects obstacles)
- [ ] BFS (and/or DFS) running step-by-step
- [ ] Map animates agent/frontier/visited
- [ ] Tree window draws and grows as search runs
- [ ] Final path highlighted in both views; unsolvable case handled
- [ ] Parameter input (GUI or saved CLI input) — *side panel UI done by Claude 10/17 (size, seed); sparsity box still to add*
- [ ] Comments/cleanup, zip
- [ ] Record + edit video

## Questions to think about before coding
- How will you store the grid, and how does that choice affect finding neighbors and drawing?
- How do you guarantee start and goal aren't placed on obstacles?
- What does the search need to remember to rebuild the path at the end?
- How will you "pause" the search between steps so the UI can redraw?
- In BFS vs DFS, what's the *only* structural difference in the code — and why does BFS give the shortest path here but DFS doesn't?

## Progress & feedback log
### 2026-10-04
- Got the assignment; chose C#. Plan: attempt each milestone myself, then review with Claude.

### 2026-10-04 — Review #1: map data generation (Map/Tile/Connection)
**Working well**
- Edge-based model (`Connection` shared by both tiles) maps directly to the assignment's "pruning edges" idea and to the graph the search will walk.
- Checkerboard parity loop creates every edge exactly once — neighbors always have opposite parity, so no duplicates. Clever.

**To fix / next**
1. **Sparsity isn't implemented yet** — every `isOpen` is `false`, so the map is fully walled. Need a `Random` + a ratio parameter that decides open/closed per connection.
2. **Pass parameters in** — size N, sparsity ratio, optional seed. A seed makes runs reproducible (good for the video + "preserve user input").
3. **Neighbor lookup is O(n) per tile → O(n²) total.** Fine at 15×15, slow at 100×100. Store tiles in a `Tile[,]` and look up `[x±1, y]`, `[x, y±1]` directly.
4. **`Vector2` is float.** Grid coords are integers; `Distance == 1` only works because sqrt(1) is exact. Use `int X, Y` (or a small struct/record).
5. **Search will need "where can I go from here?"** — add something like `Connection.Other(tile)` and `Tile.OpenNeighbors()`. That *is* the agent's limited perception + admissible moves (rubric: 20 pts).
6. Start/goal not placed yet. With edge-walls, every cell is a valid location, but a tile can be fully enclosed → unsolvable maze (must handle).
7. Minor: unused `using`s; public fields → properties eventually; height param is unnecessary if grid is square (OK to keep).

**Design question to decide:** does the ratio mean "% of edges closed" or "% of cells blocked"? Edge version draws as walls between squares; cell version draws as black squares. Either fits the spec — pick one and say it in the video.

### 2026-10-04 — Discussion: guaranteeing continuous paths
- Problem: flipping a coin per connection doesn't guarantee start→goal is connected.
- Idea: **two-phase generation**
  1. **Carve a spanning tree** over all tiles (randomized DFS / "recursive backtracker", randomized Prim's, or randomized Kruskal's w/ union-find). Every cell reachable, exactly one path between any two cells ("perfect maze").
  2. **Open extra edges by the sparsity/connectivity ratio** → creates loops, so there are multiple routes.
- Why phase 2 matters: in a perfect maze there's only *one* path, so BFS and DFS return the same route and "best route" means nothing. Loops make BFS (shortest) vs DFS (whatever it finds first) visibly different — great for the video.
- The spec says *"not all these mazes will be solvable"* → consider a toggle: guaranteed-solvable (spanning tree first) vs pure random (may be unsolvable). Solvability check = just run BFS.
- Randomized DFS carving uses a stack — same structure as DFS search later.

### 2026-10-05 — Review #2: `CreateMaze` (randomized-Prim's attempt)
Progress since #1: switched to `Tile[,]` with direct neighbor lookup ✅, added `Connection.Other()` ✅, started spanning-tree carving ✅.

**Bugs (it won't run yet)**
1. **`tiles.Length` / `tiles.Rank` are wrong for 2D arrays.** `Length` = total cells (225 for 15×15), `Rank` = number of dimensions (always 2). Use `tiles.GetLength(0)` (width) and `tiles.GetLength(1)` (height). Currently → `IndexOutOfRangeException` in `GetNeighbors` (X=14 tries X+1) and possibly the random start pick; Y-direction neighbors almost never get created.
2. **Off-by-one:** `X > 0 + 1` means X > 1, so column 1 never links to column 0 (same for Y). Should be `> 0`.
3. **`CreateMaze` opens every edge → no walls.** When a tile is processed it opens connections to *all* neighbors not yet done. For any edge (a,b), whichever end is processed first finds the other "not done" and opens it. Result: fully open grid, not a maze. Also tiles get added to `potential` multiple times.
   - **Prim's fix:** a frontier tile, when added to the maze, opens exactly **one** connection — to a random neighbor already *in* the maze. Then add its out-of-maze neighbors to the frontier (no duplicates). Alternative: keep a frontier of *connections* and only open one if its far end isn't in the maze yet.
4. **`ConnectedTiles` returns the tile itself** — the if/else is inverted. Use `connection.Other(this)`; and for search, only include `isOpen` connections.

**Smaller things**
- `done.Contains` on a `List` is O(n) → use `HashSet<Tile>` (or a `bool` on the tile).
- `Map` isn't created anywhere yet, which is why nothing has crashed.
- Nothing is committed — add a Visual Studio `.gitignore` (excludes `.vs/`, `bin/`, `obj/`) and commit.
- Still to add: sparsity param (extra openings after carving), seed, start/goal.

### 2026-10-05 — Q: random element from a HashSet?
- `HashSet` has no index, so random access = `set.ElementAt(rng.Next(set.Count))` (LINQ) — works but walks the set, O(n).
- Better: use each structure for what it's good at. `done` only needs `Contains` → **HashSet**. Frontier needs random pick → **List** (+ a HashSet or a bool on `Tile` to block duplicates).
- O(1) random removal from a List: swap the picked item with the last one, then `RemoveAt(Count - 1)` (order doesn't matter for a random frontier).

### 2026-10-05 — Review #3: `CreateMaze` after fixes
**Fixed ✅** `GetLength(0/1)` instead of `Length`/`Rank` · off-by-one (`> 0`) · `done` is a `HashSet` · no duplicate frontier entries.

**Still open**
1. **Core issue unchanged: every edge still gets opened.** Simulated the same logic in Python on 15×15 → **420 of 420** connections open (spanning tree should be **224**). Opening an edge for *every* not-done neighbor is the problem, not the data structures.
   - Fix idea: split "adding to frontier" from "opening an edge". When a tile is **picked** from the frontier, look at its neighbors that are already in `done`, pick **one** at random, open only that connection. Then add its not-done neighbors to the frontier (don't open anything yet).
2. `ConnectedTiles` still returns itself (inverted if/else) and ignores `isOpen`.
3. `potential.Contains` on a List is O(n) → mirror with a HashSet (or swap-remove pattern).
4. Still not committed; `bin/`, `obj/`, `.vs/` need a `.gitignore`.

Note: a stale `.git/index.lock` was accidentally created by Claude's `git status` check and removed — no effect on files.

### 2026-10-05 — Q: LINQ for "pick a random already-done neighbor"
- Needs `using System.Linq;`
- `Where(c => cond)` filters, `.ToList()` makes it indexable, then index with `Random.Shared.Next(list.Count)`.
- `c => done.Contains(c.Other(current))` is a lambda: "for each connection c, keep it if its other end is in the maze."
- Guard `Count > 0` — the very first tile has no done neighbors.
- Equivalent without LINQ: a `foreach` that adds matching connections to a temp list.

### 2026-10-05 — Review #4: new carving plan ("growing tree")
- Brandon's plan: pick a tile from `potential`; if it has untracked neighbors (not in done/potential), open a connection to one and add that tile to `potential`; if none, move it to `done`. ✅ This is a valid algorithm — the **Growing Tree** algorithm. Each new tile joins through exactly one opened edge → spanning tree (expect 224 open edges at 15×15).
  - Random pick from `potential` → Prim's-like (short, branchy). Always pick the newest → recursive backtracker / randomized DFS (long corridors). Easy toggle; good video talking point.
- LINQ line fixes: missing `)`, `Other()` needs `current`, check both sets:
  `current.connections.Where(c => !done.Contains(c.Other(current)) && !potential.Contains(c.Other(current))).ToList()`
  (`System.Linq` is already included via `ImplicitUsings` in the .csproj.)
- **Mismatch with plan:** lines 32–33 still add `current` to `done` and remove it from `potential` immediately. Per the plan, only do that in the "no untracked neighbors" branch.
- Simplification: "tracked" = done ∪ potential, and a tile never leaves that union → one `HashSet<Tile> visited` replaces both `Contains` checks.

### 2026-10-05 — Review #5: Growing Tree implemented
- Logic now matches the plan ✅ — LINQ filter correct, tile stays in `potential` until it's exhausted, only one edge opened per new tile.
- **One bug: `untracked.Count <= 1` should be `== 0`.** With `<= 1`, a tile with exactly one untracked neighbor is retired without carving to it. Python sim of the same logic (200 runs, 15×15): `<= 1` → only **151–192 of 225** tiles reached (150–191 open edges); `== 0` → **225/225** tiles, **224** open edges every time.
- Remaining: `ConnectedTiles` still inverted / ignores `isOpen`; `potential.Contains` O(n); commit + `.gitignore`; leftover comment block can become the method's summary comment.
- Next up: sparsity (extra openings), seed, start/goal → then drawing.

### 2026-10-05 — Seed added + Q: tree structure for picking start/goal
- `== 0` fix in ✅ · seed via `new Random(seed)` ✅ · sparsity deferred.
- Seed tips: chain constructors (`: this(w, h, Random.Shared.Next())`) to remove duplicate code; when no seed is given, *generate one and store it* so it can be shown/saved and the map reproduced (`new Random()` hides its seed).
- **Key insight: the carved maze already *is* a tree** (spanning tree of open connections). No conversion needed — just pick a root and walk it.
- **Default structure: BFS from a root over open connections → parent pointers + distances** (`Dictionary<Tile, Tile> parent`, `Dictionary<Tile, int> dist` or `int[,]`). Parent pointers = a rooted tree; following parents from any tile back to root = the path.
- Optional explicit `TreeNode { Tile, Parent, Children, Depth }` — the same class will be needed for the **search-tree visualization**, so building it now is reusable.
- Placement ideas:
  - Random start → BFS → pick goal randomly among tiles with `dist >= k` (or in a range).
  - **Longest path (tree diameter):** BFS from any tile → farthest A; BFS from A → farthest B. A–B is the hardest pair.
- Caveat: once sparsity adds loops it's a graph, not a tree — BFS still gives correct shortest distances, but distances shrink. Place start/goal *after* adding sparsity (or accept that).
- This placement BFS is the same BFS needed for the assignment's search → write it once, reuse it.

### 2026-10-14 — Status check (3 days left)
**Done:** carving (Growing Tree), seed, `ConnectedTiles` fixed, 15 wall sprites (`Assets/*.png`, named by open sides in U-R-D-L order).
**Not done:** map drawing, start/goal, search, tree window, path highlight, sparsity param, parameter input, video. Still only the initial commit in git.

**Notes**
- Sprite lookup: build the name from open sides in U,R,D,L order (or a 4-bit mask U=1,R=2,D=4,L=8 → 16 combos). Only 15 exist; "no open sides" can't happen in a spanning tree but can with random-edge mode.
- WPF: set the PNGs' Build Action to **Resource** (or Content + Copy if newer) or they won't load.
- `ConnectedTiles` still includes closed connections — search needs open-only.
- Sparsity is a **required** user parameter (Grid Gen, 20 pts) — can't skip it entirely. Simplest: after carving, open extra closed connections with probability p. For unsolvable mazes, an optional "random edges only" mode (open each connection with prob p, no carving).
- Make `Map` expose `Width`, `Height`, tile access, `Start`, `Goal`.

**Plan to finish (priority = rubric weight)**
- **Tue 10/14:** commit + .gitignore · expose map data · draw the map with sprites in MainWindow.
- **Wed 10/15:** start/goal (simple random w/ min BFS distance) · `Search` class with a `Step()` method (BFS queue / DFS stack, visited, parent) · `DispatcherTimer` calls `Step()` and redraws → agent/frontier/visited on map.
- **Thu 10/16:** tree window (`TreeNode`, depth → y, order → x, redraw each step; show only nearby layers if big) · path highlight in both views · stats (path length, states expanded) · sparsity param · parameter input window.
- **Fri 10/17:** comments/cleanup · zip · record 3–5 min video · submit before 11:59pm.

### 2026-10-14 — Review #6: `TileState` enum + `SetState()`
- Idea is good: store which sides are open → pick sprite.
- `SetState()` is unfinished: never filters `isOpen`, never adds to `directions`, never assigns the state.
- **Direction sign is flipped:** `this.position - other.position` gives (-1,0) when the neighbor is to the *right*. Use `other - this`. Also decide Y: on screen, y+1 = **Down**.
- **Suggest a `[Flags]` enum** instead of 15 named combos: `None=0, U=1, R=2, D=4, L=8`. Then `state |= TileState.R` per open side — no 15-way mapping. Bonus: `ToString()` of a flags value lists names in value order (U, R, D, L) → `state.ToString().Replace(", ", "") + ".png"` gives exactly the sprite file names.
- Current enum's default (0) is `D` — a fresh tile silently claims "open down". Flags version defaults to `None`.
- Consider a computed property instead of a stored field so it can't go stale after sparsity opens more edges.

### 2026-10-15 — Review #7: `[Flags]` TileState + SetState
- ✅ Filters `isOpen`, direction sign fixed (`other - this`), uses `|=`.
- **Bug: flag values must be powers of 2.** `D = 3` is binary `011` = `U | R`, so setting D also turns on U and R. Use `None = 0, U = 1, R = 2, D = 4, L = 8`.
- **Y direction:** code maps `Y == 1 → U`. If the map is drawn with `Canvas.Top = y * size` (WPF y grows downward), y+1 is **Down** → sprites won't line up. Either swap U/D here or flip y when drawing — just be consistent.
- `SetState()` isn't called anywhere yet → call it for every tile after `CreateMaze()` (and again after sparsity). Reset `connectionState = TileState.None` at the start so it's safe to call twice.
- Cleanup: unused `directions` list; unused `using System.CodeDom.Compiler`.

### 2026-10-15 — Review #8: SetState wired in
- ✅ Flag values fixed (`None=0, U=1, R=2, D=4, L=8`) · ✅ `SetState()` called for every tile at end of `CreateMaze()`.
- Placement: fine for now, but once sparsity opens more edges *after* carving, states will be stale. Move the loop into the constructor after all generation steps (e.g. `CreateMaze(); AddSparsity(); UpdateTileStates();`).
- Still open: Y→U/D mapping must match drawing direction; reset `connectionState = None` at start; remove unused `directions` list; constructors duplicate code (chain with `: this(...)`).
- **Next: draw the map in MainWindow.**

### 2026-10-15 — Q: loading sprite images in WPF
1. Mark PNGs as resources — in `.csproj`: `<ItemGroup><Resource Include="Assets\*.png" /></ItemGroup>` (or VS Properties → Build Action: Resource).
2. Name the canvas: `<Canvas x:Name="MapCanvas"/>` so code-behind can reach it.
3. Load with a pack URI: `new BitmapImage(new Uri($"pack://application:,,,/Assets/{name}.png"))`, `name = tile.connectionState.ToString().Replace(", ", "")`.
4. Per tile: `new Image { Source = ..., Width = size, Height = size }` → `Canvas.SetLeft/SetTop` → `MapCanvas.Children.Add(img)`.
- Sprites are **10×10 px** → scaled up they blur. Use `RenderOptions.SetBitmapScalingMode(img, BitmapScalingMode.NearestNeighbor)` (or set it once on the Canvas) for crisp pixels.
- Cache the 15 bitmaps in a `Dictionary<TileState, BitmapImage>` instead of loading 225 times.
- `TileState.None` has no sprite (`"None.png"` would throw) — only happens on a 1×1 map, but guard it.
- `Map.tiles` is now `public` ✅ (a read-only property would be cleaner later).

### 2026-10-15 — Review #9: first drawing attempt (nothing shows)
Progress: `SetTileStates()` moved to the constructor ✅, `MapCanvas` named ✅, loop creates `Image`s ✅, `Tile.ToString()` builds sprite name ✅.
**Why nothing appears**
1. **PNGs aren't resources** — `.csproj` unchanged since 10/04, no `<Resource Include="Assets\*.png" />`. Pack URI throws "Cannot locate resource"…
2. …and the **empty `catch { }` swallows it**, so it fails silently. Remove it or at least `Debug.WriteLine(ex.Message)`.
3. **`SetState()` reset is inside the loop** — `connectionState = None` runs every iteration, so only the *last* connection counts (often → `None` → `NONE.png` → another swallowed exception). Move the reset above the `foreach`.
**Smaller**
- `size = 10` → whole 10×10 map is 100 px. Try 40 + `NearestNeighbor` scaling.
- Y→U mapping still to verify once visible.

### 2026-10-15 — ✅ Map generates and displays
- Fixed: PNGs as `Resource` in .csproj, reset moved above loop, Y mapping swapped (y+1 = D), `size = 30`, empty catch removed.
- **Still only the initial commit — commit now.**
- Next (Wed plan): start/goal placement (BFS distance) → `Search` class with `Step()` (BFS queue / DFS stack, visited, parent) → `DispatcherTimer` redraws agent/frontier/visited. Use colored overlays (semi-transparent `Rectangle`s) on top of the sprites, or redraw the whole canvas each step.

### 2026-10-15 — Q: wiring the Regen button
- Hook up a click handler: `Click="RegenButton_Click"` in XAML (or double-click the button in the designer) → `private void RegenButton_Click(object sender, RoutedEventArgs e)` in code-behind.
- Pull the drawing loop out of the constructor into `DrawMap()`; start it with `MapCanvas.Children.Clear()` so old tiles don't pile up. Constructor and button both call: `tileMap = new Map(...); DrawMap();`
- Layout: designer-drag margins (`Margin="0,0,661,0"`) break on resize. Use `Grid.ColumnDefinitions` (fixed-width left column + `*` map column) and a `StackPanel` for controls.
- That side panel = the **parameter input** requirement: `TextBox`es for size / seed / sparsity, read with `int.TryParse(SizeBox.Text, out int n)`. Show the seed used so a maze can be reproduced ("preserve user input").

### 2026-10-15 — Q: scale the maze to the window
- **Easiest: wrap the Canvas in a `Viewbox`** (`Stretch="Uniform"` keeps it square). Viewbox scales its child to fit, so overlays/agent/path scale too.
- Gotcha: a `Canvas` has no size of its own → Viewbox sees 0×0. In `DrawMap()` set `MapCanvas.Width = cols * size; MapCanvas.Height = rows * size;`.
- If hairline seams appear between tiles: `RenderOptions.EdgeMode="Aliased"` on the Canvas; keep `NearestNeighbor` scaling for crisp pixels.
- Alternative: handle `SizeChanged`, recompute `size = Math.Min(w / cols, h / rows)`, redraw — more code, no real benefit here.

### 2026-10-15 (Thu) — Regen button works; revised plan
- Regen button wired ✅, Viewbox scaling ✅.
- Fix: add `MapCanvas.Children.Clear()` before drawing (regens stack images); `Grid.Column="1"` does nothing without `ColumnDefinitions`; still margin-based layout; **still not committed**.
- ⚠️ Day labels in the 10/14 plan were off by one (10/14 was Wed). Revised:
  - **Thu 10/15:** start/goal on `Map` + draw markers · `Search` class w/ `Step()` · Start button + `DispatcherTimer` animating visited/frontier/agent.
  - **Fri 10/16:** tree window · path highlight both views + stats · sparsity param · parameter inputs in side panel.
  - **Sat 10/17:** comments/cleanup · zip · record 3–5 min video · submit by 11:59pm.

### 2026-10-16 (Fri) — Q: reading width/height from text boxes
- Used `RichTextBox` → its text lives in a `FlowDocument` (needs `new TextRange(box.Document.ContentStart, box.Document.ContentEnd).Text`, which adds a trailing newline). **Swap to plain `TextBox`** → just `widthBox.Text`.
- Parse safely: `int.TryParse(widthBox.Text, out int w)` + clamp (e.g. 2–100), fall back to 15 (spec's default test case).
- ⚠️ Build will fail: XAML references `RichTextBox_TextChanged` and `CheckBox_Checked` but code-behind has no such methods. Remove the attributes (read values on Regen click instead) or add the handlers.
- Designer leftovers (`RenderTransform`, `Run Text="RichTextBox"`) can go.
- Regen still hard-codes `new Map(30, 30)` and `30 * size`; still missing `Children.Clear()`.
- ⚠️ **Priority check:** due tomorrow night and the search (45 pts) + tree (25 pts) aren't started. Keep UI minimal until `Search.Step()` works.

### 2026-10-16 — Q: what is the "graph view"?
- Yes — it's the **search tree**, drawn upside-down: root = start at top, each discovered tile becomes a child of the tile it was discovered from, one row per depth. Must be in its **own window**, grow every `Step()`, and highlight the final path.
- It's *not* the maze redrawn — it's what the search has explored. Data = the search's `Parent` dictionary (child → parent). No separate structure needed; build children lists from it or add a `TreeNode` when a tile is discovered.
- Layout (simple): y = depth × rowHeight; x = order of discovery within that depth. For BFS this gives no crossing edges. Better: x of a leaf = next free slot, parent x = average of its children.
- DFS trees get very deep → spec allows showing only local layers (current node, 1–2 ancestors, its children). Could also wrap the tree canvas in a `ScrollViewer`.
- Colors: match the map — visited, frontier, current, final path.
- Depends on `Search` existing → build Search first.

### 2026-10-16 — Start/goal plan: pick from the 4 longest pairs
- Brandon's idea: candidates = wall-adjacent tiles, find the 4 longest pairs, choose one at random.
- "Wall-adjacent" → choose: **border tiles** (on the map's outer edge; matches spec's "edge" placement idea) or **dead ends** (exactly 1 open side). Border is simpler/more predictable.
- Distance must be **maze distance (BFS steps)**, not straight-line/Manhattan.
- Algorithm: helper `Dictionary<Tile,int> Distances(Tile from)` (BFS over open connections) → run it from each candidate → record every pair (a, b, dist) with b after a (skip duplicates) → sort by dist descending → take top 4 → `rand.Next(4)` → randomly swap which end is start vs goal.
- Cost: 15×15 has 56 border tiles × 225 tiles per BFS ≈ 12.6k steps (trivial); 100×100 ≈ 4M (still fine).
- Gotcha: the top 4 pairs often share an endpoint or use neighboring tiles → little variety. Options: require the 4 pairs to have distinct endpoints, or pick from top 10%.
- Use the seeded `rand` so the same seed gives the same start/goal. Run after sparsity (loops shorten distances).
- Video note: placement uses full map knowledge, but the **agent's search doesn't** — it only sees its 4 neighbors.
- Reuse: the same BFS core becomes `Search.Step()`.

### 2026-10-16 — Start/goal plan (final): best pair per edge
- Plan: for each of the 4 edges, find the tile on it with the longest **maze distance** to a tile on a *different* edge → 4 candidate pairs → pick one at random. ✅ Better variety than "top 4 overall".
- Edges: top `y = 0`, bottom `y = h-1`, left `x = 0`, right `x = w-1`. Small helper `List<Tile> EdgeTiles(int edge)`.
- Per edge: for each tile `a` on it → `Distances(a)` → check every border tile `b` not on `a`'s edge → keep the max (a, b, dist).
- Gotchas:
  - **Duplicate candidates:** the longest overall pair (top↔bottom) is usually the winner for *both* its edges → only ~3 distinct options. Fine, or dedupe.
  - **Corners** belong to 2 edges — decide whether a corner counts as "on" both (simplest: "different edge" = b isn't on any edge a is on).
  - **Ties** are common — keep first, or randomly pick among ties.
- Cost ≈ one BFS per border tile (4(n-1) BFS runs) — trivial at 15×15.

### 2026-10-16 — Review #10: `GetRow`/`GetColumn` + `Distances()`
**GetRow / GetColumn**
- Loop `1 … n-2` skips corners — nice if intentional (dodges the corner-on-two-edges problem).
- **Bug:** `GetRow` loops to `height` but walks along x → should be `width`. Hidden on square maps, breaks on non-square.
**Distances (BFS)**
- **Q: when to add the start to `visited`?** Right after enqueueing it, *before* the loop, with distance 0. Rule: mark a tile visited when it's *discovered* (enqueued), not when it's dequeued. Otherwise the start gets rediscovered from its neighbor and given a wrong distance.
- **Distance bug:** one `distance` variable that never changes → everything gets 0. Fix: `visited[next] = visited[curr] + 1` — each tile is one more than the tile it was found from. No level counter needed.
- **Walks through walls:** doesn't check `connection.isOpen` → gives grid distance, not maze distance.
- **Missing `return visited;`** → won't compile.
- Tidy: store `connection.Other(curr)` in a variable instead of calling it 3×.

### 2026-10-17 (Sat, due tonight) — Review #11: LINQ for start/goal
- First attempt issues: `OrderBy(x => x.Value.Values)` sorts by a *collection* → runtime crash; 2nd `OrderBy` replaces the 1st (use `ThenBy`); `.First()` returns a KeyValuePair not a Tile; `connections.Count == 3` is always true for non-corner edge tiles; only picks a start, not a pair.
- **LINQ fix: flatten the nested dictionary with `SelectMany`** into `(Start, End, Distance)` tuples, then sort/pick:
  `edge.SelectMany(a => others.Select(b => (Start: a, End: b, Distance: tileDistances[a][b]))).MaxBy(p => p.Distance)`
  where `others = border.Except(edge)`. `MaxBy` (.NET 6+) = best item without sorting.
- One call per edge → 4 candidates → `rand.Next(candidates.Count)`.
- ⏰ Time triage: search + animation (45) and tree (25) + video still left. Fallback = random start/goal if this takes > 20 min.

### 2026-10-17 — Review #12: skipping duplicate start/goal pairs
- Duplicate = same two tiles in either order: (A,B) == (B,A). Check before adding: `options.Any(o => (o.Item1 == p.Start && o.Item2 == p.End) || (o.Item1 == p.End && o.Item2 == p.Start))`.
- Better: put that check *inside* the query — `.First(p => !options.Any(...))` → if the best pair is taken, it automatically takes that edge's next-best → always 4 distinct options.
- `Where(x => x.End.connections.Count == 3)` = "End is a non-corner border tile" (border tiles have 3 connections incl. closed, interior 4, corners 2). Clever — but comment it, and it still allows End on the *same* edge → add `!edge.Contains(x.End)`.
- Compile error: `longest` is first an `IEnumerable`, then assigned a tuple via `.First()`.
- The 4 copy-pasted blocks → loop over `new[] { startingCol, startingRow, endingCol, endingRow }`; only the first block currently builds an option.

### 2026-10-17 4:30pm — ✅ Start/goal placement working
- `Distances()` now correct (start added at 0, `visited[curr] + 1`, checks `isOpen`, returns). `GetRow` uses `width` ✅.
- Final approach: BFS from every non-corner border tile → single longest (start, end) pair overall. Deterministic per maze (no random pick among options) — fine.
- Note: `End` can be *any* tile (not restricted to the border); add `.Where(x => x.End.connections.Count == 3)` if it should be on an edge.
- Video talking point: placement uses BFS with full map knowledge → hardest pair; the agent's search does not.
- ⚠️ Still only the initial commit.
**Tonight's timeline (~7.5 h left)**
- 4:30–6:00 `Search` + `Step()` + Start button + timer overlays
- 6:00–8:00 tree window + path highlight in both views + stats
- 8:00–8:30 minimal sparsity, comments
- 8:30–10:30 record/edit 3–5 min video
- 10:30–11:30 zip + submit (buffer)

### 2026-10-17 — 📅 Due date moved to **Sun 10/18 11:59pm**
**Revised plan**
- **Sat night:** commit → `Search` + `Step()` + Start button + timer overlays on map → (if time) start tree window.
- **Sun daytime:** tree window + path highlight both views + stats → sparsity param + inputs → comments/cleanup → commit.
- **Sun evening:** record/edit 3–5 min video (aim to start by ~6pm) → zip → submit with buffer.

### 2026-10-17 — UI cleanup (done by Claude at Brandon's request)
- `MainWindow.xaml` rebuilt: 2-column `Grid` (200px control panel + map), no more drag margins. Panel groups: **Maze** (Width, Height, Seed, Random locations checkbox, *New Maze*, *Rebuild From Seed*), **Search** (BFS/DFS combo, step-delay slider, *Start Search*), **Status** (size, seed, start, goal). Map in a bordered `Viewbox` with NearestNeighbor scaling.
- `MainWindow.xaml.cs`: `GenerateMap(newSeed)`, `ReadSize()` (clamps 3–100, default 15; min 3 because `GetColumn/GetRow` skip corners → 2×N has no edge tiles → crash), `DrawMap()` clears canvas first, `AddSprite()`, sprite cache. Maze generated on startup. Seed always shown → reproducible ("preserve user input").
- `StartSearchButton_Click` is a **stub with a TODO** — Brandon writes the search.
- `randomLocationsBox` exists but isn't wired to anything yet.
- Originals backed up in `CS461Program1/_ui_backup/`. Not compile-tested by Claude (no .NET SDK available) — build in VS to confirm.

### 2026-10-18 — UI: start/end fields added (not wired)
- Added separate X/Y boxes: `startXBox`, `startYBox`, `endXBox`, `endYBox` (Maze group, above the Random locations checkbox). No code-behind yet — to wire: `int.TryParse` each, check `0 ≤ x < width`, `0 ≤ y < height`, and use those tiles instead of `GetStartEnd()` when `randomLocationsBox` is unchecked.

### 2026-10-18 — Q: cleaning up the Map constructors
- Two constructors repeat the same 7 lines. Fix with **constructor chaining**: the seedless one calls the seeded one with `: this(width, height, Random.Shared.Next())` and has an empty body. All real work lives in one place.
- Store the seed (`public int Seed { get; }`) so a random maze can still be reproduced.
- Alternative: one constructor with an optional parameter (`int? seed = null`). Chaining reads clearer.
- Future params (sparsity) → add to the main constructor with a default (`double sparsity = 0`) so existing calls keep compiling.

### 2026-10-18 — Enter moves between start/end boxes (Claude)
- Enter was regenerating because the New Maze button had `IsDefault="True"` (Claude's earlier change; Brandon removed it).
- Added `KeyDown="MoveFocusOnEnter"` on startX/startY/endX/endY + handler using `MoveFocus(new TraversalRequest(FocusNavigationDirection.Next))` — same as Tab. Backups of the previous files in `_ui_backup/*.before-enter.bak`.
- Notes for wiring: `startXBox` has designer-drag layout (`Grid.ColumnSpan="3"`, fixed width/margin) unlike the other three — should be `Grid.Column="1"`. `TextChanged` fires when `SetStartAndEndTextBoxes()` fills the boxes, so don't regenerate inside it. In `ReadStartLocation`, a failed `TryParse` gives 0, which passes the bounds check — check its return value.

### 2026-10-18 1pm — Review #13: moving start/end sprites
- Flow is good: Enter in Y box → `ReadAndSet…Location()` → validate → update `tileMap.start/end` → `MoveSprite`, else restore the boxes.
- `MoveSprite` is empty. Need a reference to the existing marker `Image`: have `AddSprite` **return** the Image, keep `startImage`/`endImage` fields from `DrawMap()`, then `MoveSprite` = `Canvas.SetLeft/SetTop`. (Simplest alternative: just call `DrawMap()` again.)
- Bugs: failed `TryParse` → 0 → passes bounds (blank box = 0). Use `if (int.TryParse(..., out x) && int.TryParse(..., out y) && inBounds)`. Also block start == end.
- Status panel still shows old start/goal after a move → pull status text into `UpdateStatus()` and call it after moves.
- Start/End methods are near-duplicates — optional merge.
- ⏰ Due tonight; `Search` still not started.

### 2026-10-18 1:30pm — Full status check (due tonight 11:59pm)
**Rubric status**
| Criteria | Pts | Status |
|---|---|---|
| Grid gen | 20 | ✅ maze, size, seed, start/goal editable · ❌ sparsity param |
| Agent constraints | 20 | ❌ no agent yet (`Distances` respects walls — reuse) |
| Search | 25 | ❌ not started |
| Tree vis | 25 | ❌ not started |
| Code/video | 10 | partial |
**Bugs found**
1. `MoveFocusOnEnter`: endY branch clears focus, then falls through to `MoveFocus(Next)` anyway → needs `else`.
2. `GetStartEnd()` is deterministic → "Random locations" checkbox always gives the same pair. Rename (e.g. "Auto: farthest pair") or add randomness.
3. Tabbing through a start/end box without changing it still unchecks Random locations (LostFocus always applies).
4. Still: blank box → 0 (TryParse), start == end allowed, status panel not updated after a move.
5. Cleanup: unused usings (Map: `Microsoft.Windows.Themes`, `Media3D`, `X509Certificates`…; Tile: `CodeDom`), unused `directions`, `ConnectedTiles` ignores `isOpen`, `startXBox` layout.
- `GetColumn/GetRow` now include corners → MinSize 3 no longer required.
- **Git: still only the initial commit. No .gitignore. `_ui_backup/` should be deleted before zipping.**
**Plan:** commit now → Search+timer (~1.5h) → tree window (~2h) → sparsity (~20m) → cleanup → video from ~7–8pm → zip+submit by ~10:30.

### 2026-10-18 — Search design guide (Brandon starting BFS/DFS)
- New `Search.cs`. Fields: `Map`, `Goal`, `useDfs`, frontier, `HashSet<Tile> Visited`, `Dictionary<Tile, Tile> Parent`, `Tile? Current`, `Status` (Running/Found/NoPath), `Expanded` count.
- **One frontier for both:** `LinkedList<Tile>` — always `AddLast`; BFS takes `First` (queue), DFS takes `Last` (stack). Single code path → "the only difference between BFS and DFS is which end of the frontier you take from" (video line).
- `Step()`: empty frontier → NoPath · take next → `Current` · `Current == Goal` → Found · else for each **open** connection to an unvisited tile: mark visited, set parent, add to frontier (= agent perception + legal moves, 20 pts).
- `GetPath()`: follow `Parent` from Goal back to Start, reverse.
- Mark visited on discovery (both). DFS that marks on push isn't textbook-order DFS but is still depth-first and complete — fine; can mention.
- UI: `DispatcherTimer` (interval = `speedSlider.Value` ms), Tick → `Step()` → update overlays; stop when not Running, highlight path, show path length + expanded. Overlays: `Dictionary<Tile, Rectangle>` created once, recolor per tick (visited / frontier / current / path). Stop timer on New Maze.

### 2026-10-18 2:20pm — Review #14: first DFS (`Search.cs`)
✅ Good: open-connection check + skip visited (agent constraints), `Parent` recorded, `count` of expanded, one-step-per-call shape.
**Bugs**
1. **Never removes from `next`** — reads `next[Count-1]` but no `RemoveAt`. At a dead end nothing is pushed, so the same tile is "current" forever → infinite search, `count` climbs. Fix: `next.RemoveAt(next.Count - 1)` after reading.
2. Visited is marked on *pop*, but there's no "already visited?" check when popping → once loops exist (sparsity) a tile can be pushed twice and expanded twice. Add `if (Visited.Contains(current)) return false;` right after popping (textbook DFS: mark on pop, skip duplicates). Overwriting `Parent` is then correct (last push wins).
3. `Status.Done` can't tell found vs no path → `Found` / `NoPath` (UI + "unsolvable" requirement).
**Smaller**
- `BSF` typo → `BFS`.
- BFS will be identical except which end it takes → one `Step()` with `int i = type == SearchType.DFS ? next.Count - 1 : 0;` (great video line).
- `Parent` and `current` private → UI/tree need them; add `GetPath()`.
- Trailing `next.Count <= 0` check is redundant (next call handles it) but harmless.

## Related
- [[CS461 - Artificial Intelligence]] · [[AI Agent]] · [[Search & Retrieval]]
