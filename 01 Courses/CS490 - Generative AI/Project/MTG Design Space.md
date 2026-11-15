---
type: note
course: CS490
---

# MTG Design Space Explorer — Project Ideation Log
**CS 490 / CS 5590 – Generative AI**
*University of Missouri-Kansas City*

---

> This document captures a conversation developing the conceptual foundation for a research project applying NLP embedding techniques to Magic: The Gathering card design space analysis. The ideas emerged organically from a broader discussion about tokenization, embeddings, and game AI.

---

## Part 1: Precursor Ideas — Game AI & Embeddings

### Neural Networks for Card Games (Artifact)

The core problem of feeding structured game state into a neural network is analogous to the tokenization problem in NLP — raw game data is heterogeneous and structured, not directly consumable by a neural net.

**The solution mirrors the NLP pipeline:**
- Each card/unit becomes a feature vector (equivalent to a token embedding)
- Properties like mana cost, attack, health, keywords, position, and ownership are encoded numerically
- Variable numbers of entities on a board are handled by treating the game state as a **set of objects** fed into an attention-based architecture

For a game like Artifact with three simultaneous lanes, the architecture needs to capture both local (within-lane) and global (cross-lane) relationships.

---

### Hierarchical Positional Embeddings

For a three-lane card game, a single positional embedding isn't sufficient. The solution is **two layers of positional embedding**:

```
Card embedding
  + Local positional embedding  (position within lane — what's near me here)
  + Global positional embedding (which lane — left, middle, right board)
──────────────────────────────
Final entity representation
```

This gives attention heads the representational affordance to specialize — some heads learn lane-local patterns, others learn cross-lane strategic patterns. A third temporal dimension encoding combat phase (pre-combat, lane 1 resolution, lane 2 resolution, lane 3 resolution, shopping) could be added as a third positional axis.

**Key insight:** the geometry of the game *is* the positional encoding problem. Define coordinates that capture what "near" means in the game's rules, and the attention mechanism figures out the rest.

---

### Entity Embeddings with Buff Stacking

Each unit on the board would have a compositional representation:

```
Base card embedding        (fundamental card identity)
  + Buff embeddings        (current state modifications, each buff has its own vector)
  + Local positional embedding
  + Global positional embedding
  + Phase embedding
──────────────────────────────
Final contextual representation
```

**Emergent behavior:** a heavily buffed 2/2 creep that receives +4/+4, Cleave, and Retaliate would have its vector drift in embedding space toward the region occupied by heroes with similar stat profiles and keywords. The model implicitly treats it more like a hero *without being told to* — this emerges from the geometry.

**Stripping positional embeddings** reveals a pure semantic space of unit capability. You could query this space to find which buff combinations move a base creep closest to a specific hero's embedding region — discovering optimal buff targets analytically rather than through intuition.

---

### Finding Design Niches via Embedding Gaps

If all base unit embedding vectors are plotted in capability space, clusters form naturally around archetypes. **Sparse regions between dense clusters represent design niches that exist conceptually but have no unit filling them.**

This is the same principle as finding semantic gaps in multilingual vocabulary space — a well-defined geometric region with no nearby tokens indicates a concept that exists but hasn't been lexicalized (or in this case, designed).

---

## Part 2: The Magic: The Gathering Application

### Core Concept

Every Magic card ever printed can be represented as an embedding vector encoding its properties — mana cost, card type, power/toughness, keywords, ability text (processed through a language model), format legality, and so on. This creates an **n-dimensional design space** where geometric proximity = functional similarity.

**Clusters that would emerge naturally:**
- Aggro one-drops
- Control finishers
- Combo enablers
- Utility lands
- Ramp spells
- Counterspells
- ...and finer-grained structure human taxonomy misses

---

### The Topology of Design Space

The embedding space can be organized into zones:

```
Galactic center
  → Most "average" card (likely a vanilla 2/2 for 2 mana)
  
Core known space
  → Dense clusters, well-explored design territory
  → High confidence on power level prediction (many historical data points)

Frontier known space  
  → Sparse but within the convex hull of existing cards
  → Can triangulate expected behavior from neighboring cards
  → Sparse regions may indicate consciously avoided design territory

Unknown space
  → Outside the convex hull entirely
  → Extrapolating beyond what's been designed before
  → High uncertainty — genuinely novel but unpredictable
```

Multiple confidence shells radiate outward from the centroid — inner shells have tight power level prediction bands, outer shells have wide bands. Designing a card in the outermost shell means "we genuinely don't know how this plays out."

---

### Win Rate as Gravity

Win rate and play rate data are layered onto the embedding space as a **gravitational field**:

- Each existing card exerts gravitational influence on nearby regions, weighted by win rate and falling off with distance
- **High win rate cards** — strong positive gravity, danger zones; surrounding frontier space is suspect
- **Low win rate cards** — negative gravity; surrounding space is predicted underpowered  
- **Banned/restricted cards** — black holes; regions to actively avoid
- **Beloved fair cards** — stable anchors; nearby frontier space is promising

**Predicted win rate at any unoccupied point** = weighted sum of gravitational influence from surrounding cards, falling off with distance.

**In frontier space:** multiple nearby gravitational sources allow a reasonable resultant prediction.

**In unknown space:** too far from existing cards for meaningful gravitational influence. A *direction* can be identified (trending toward danger zone or safe zone) but magnitude is undefined until a card is printed there and played.

---

### Gravitational Interaction Effects

Two individually fair cards can combine to produce a power level neither predicts alone — their individual embedding vectors sit in safe space but their *combined* vector lands near a danger zone.

Historical example: Splinter Twin + Pestermite — neither card was problematic individually.

A gravitational model that only evaluates individual card positions misses this. A model that also evaluates **pairwise and multi-card vector relationships** would flag these combinations proactively.

---

### Card Pairings as BPE Vocabulary

Borrowing directly from Byte Pair Encoding: when two tokens (cards) co-occur in winning decks above a frequency threshold, they earn their own **merged embedding vector** — a new point in design space representing the combination as a unit.

**Vocabulary hierarchy:**

```
Single cards          — base vocabulary
Common pairs          — first-order merges  
Common triplets       — second-order merges
Archetype cores       — high-order merges (full combo/engine)
```

**Frequency threshold:** merges are triggered by win-rate-weighted co-occurrence frequency, not raw frequency. Pairs that appear together specifically in winning contexts earn vocabulary entries.

**Practical output:** when a new card is proposed, automatically query — which existing pairing vectors does this card's embedding sit near? If the answer includes high-gravity danger zone pairings, that's a quantitative flag that this card likely enables broken combinations even if its individual card vector looks safe.

This automates the combinatorial intuition experienced players develop over years — the ability to look at a new card and immediately think "this goes infinite with X."

---

### Decoding Frontier Space to New Cards

A point sampled from frontier space can be decoded back into a concrete card design — mana cost, card type, power/toughness, keyword abilities, rules text. This is the same as generative AI's latent space decoding, applied to card design.

**Fidelity by zone:**
- **Dense known space** — decoder well-constrained by nearby training examples; outputs are coherent variations on existing archetypes
- **Frontier space** — decoder interpolates between known regions; outputs are coherent blends of surrounding archetypes (e.g., a point between "efficient blue counterspell cluster" and "red burn spell cluster" might decode to a modal spell)
- **Unknown space** — decoder extrapolates; genuinely novel but unpredictable, requires human designer review

**The gravitational filter:** before a decoded card reaches a designer, run it through the gravitational model — predicted win rate, predicted play rate, pairing vocabulary interactions with every existing card. Cards that decode into danger zones get flagged. Cards in the gravitational valley between safe clusters (high play rate, fair win rate) get prioritized as promising designs.

---

## Part 3: Project Architecture

### Data Sources

| Data | Source | Notes |
|---|---|---|
| Card properties | Scryfall API (free) | Every card ever printed; clean structured data |
| Tournament decks | MTGTOP8, MTGGoldfish | Co-occurrence and win rate data; requires scraping |
| Win rates per card | MTGGoldfish | Per format; hardest data engineering problem |
| Format legality | Scryfall API | Included in card data |

### Suggested Tech Stack

| Component                     | Tools                                           |
| ----------------------------- | ----------------------------------------------- |
| Data collection               | Python, Scryfall API, BeautifulSoup             |
| Data processing               | Pandas, NumPy                                   |
| Text encoding (card text)     | HuggingFace Transformers                        |
| Embedding model               | PyTorch, Variational Autoencoder                |
| Dimensionality reduction      | UMAP                                            |
| Visualization                 | Plotly (interactive 3D)                         |
| Decoder (new card generation) | PyTorch, fine-tuned language model on card text |

### Staged Development Plan

**Stage 1 — Embedding & Visualization** *(completable first milestone)*
- Pull all cards from Scryfall API
- Encode each card as a feature vector (numerical fields + one-hot categoricals + text embeddings)
- Train a VAE to compress to a dense embedding space
- Use UMAP to project to 2D/3D
- Visualize clusters — validate that meaningful structure emerges

**Stage 2 — Gravitational Layer**
- Scrape win rate and play rate data per card per format
- Add as color/size dimensions to the visualization
- Identify danger zones and safe zones empirically

**Stage 3 — Pairing Vocabulary**
- Scrape tournament deck co-occurrence data
- Implement BPE-style frequency-threshold merging for card pairs
- Add pairing vectors to the space
- Build the "new card → dangerous pairing" query tool

**Stage 4 — Decoder** *(most technically challenging)*
- Fine-tune a language model on Magic card oracle text
- Train decoder to map embedding vectors → card properties + rules text
- Sample from frontier space and decode to candidate card designs
- Run candidates through gravitational filter before output

### Research Framing

This project sits at the intersection of:
- **Representation learning** — embedding heterogeneous game objects into a shared vector space
- **Generative modeling** — decoding latent space samples to novel designs
- **Game balance analysis** — using historical play data to map power level topology
- **Design space exploration** — identifying unexplored but viable regions in a constrained creative domain

Potential research questions:
1. Do embedding clusters in card design space correspond to player-recognized archetypes, and what finer-grained structure emerges that human taxonomy misses?
2. Can a gravitational win-rate model predict format health problems for new cards before they are printed, using only their embedding position and pairing interactions?
3. What does frontier space between existing clusters look like when decoded — do the generated cards represent coherent novel design directions?
4. How has the "danger zone" boundary shifted across Magic's 30-year history as the card pool grew?

---

## Key Conceptual Connections to Course Material

| Project Concept | Course Concept |
|---|---|
| Card feature vector | Token embedding |
| Card property encoding | Tokenization |
| Embedding space clusters | Semantic similarity in vector space |
| Buff stacking on base vector | Contextual embeddings updating base representation |
| Hierarchical positional encoding | Positional embeddings |
| Pairing vocabulary via frequency threshold | BPE merge algorithm |
| Decoder from latent space | Generative decoding / language model output |
| Gravitational win rate field | Supervised signal layered on embedding space |
| Frontier vs unknown space | Distribution shift / out-of-distribution generalization |

---

*Log captured: June 2026*
*Course: CS 490 / CS 5590 — Generative AI, UMKC*
