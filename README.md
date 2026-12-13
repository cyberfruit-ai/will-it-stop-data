# Will It Stop? — Ballistics Barrier & Velocity Dataset

Open dataset from the physics engine behind **[Will It Stop?](https://willitstop.com/)** (iOS, published by [Cyberfruit](https://cyberfruit.ai/)): **160 simulated barrier setups** (16 everyday objects × 10 rounds, 1,000 Monte Carlo takes per setup = **160,000 simulated takes**) plus **30 sourced factory muzzle-velocity loads**.

> **Important notice:** *Simulated by the Will It Stop? physics engine; no round was fired; not a test, a rating or advice.*

- **Live dataset documentation:** https://willitstop.com/data/
- **Zenodo archive (DOI):** https://doi.org/10.5281/zenodo.25147034 (all versions: https://doi.org/10.5281/zenodo.25147033)
- **Kaggle dataset:** https://www.kaggle.com/datasets/cyberfruitteam/what-stops-a-bullet-160000-simulated-takes
- **Hugging Face dataset:** https://huggingface.co/datasets/whatAboutThis/will-it-stop-barrier-simulation
- **Full barrier matrix & comparisons:** https://willitstop.com/what-can-stop-a-bullet/
- **Speed tables & 100-yard race:** https://willitstop.com/how-fast-does-a-bullet-travel/
- **Physics methodology & 72 reference cases:** https://willitstop.com/methodology/
- **Dated corrections log:** https://willitstop.com/corrections/
- **Game on the App Store:** https://apps.apple.com/app/id6835567892

---

## Files in this repository

| File | Rows | Description |
|---|---:|---|
| `data/will-it-stop-matrix.csv` | 160 | 10 rounds × 16 objects at 10 yd, square-on impact, 1,000 Monte Carlo takes each (engine `b305df7+review2511+w26`) |
| `data/will-it-stop-matrix.json` | 160 | Same barrier matrix with full column definitions, methodology metadata, and licence notice |
| `data/will-it-stop-speeds.csv` | 30 | 20 common factory loads + 10 fastest factory loads with test-barrel notes, ft/s, mph, m/s, km/h, Mach, and manufacturer source URLs |
| `examples/analyze.py` | — | Minimal zero-dependency Python 3 script reproducing key summary tables from the CSVs |
| `CITATION.cff` | — | Citation File Format metadata for academic, journalistic, and Zenodo/DOI citation |

---

## Selected simulated findings (`b305df7+review2511+w26`)

All barrier rows simulate a 10-yard, square-on shot across 1,000 Monte Carlo takes per setup. *"Objects to stop (9/10)"* means that many objects in a row stop the round in at least 90% of takes.

| Round | Object | 1 object stops | Objects to stop (9/10) | Most common stop | Speed after 1 object | Notes / Page |
|---|---|---:|---:|---:|---:|---|
| 9mm pistol (124 gr FMJ) | 1.5 L water bottle | 0% | 8 | 7th | 1,026 ft/s | [Can water stop a bullet?](https://willitstop.com/can-water-stop-a-bullet/) |
| 5.56 rifle (55 gr FMJ) | 1.5 L water bottle | 0% | 5 | 4th | 2,803 ft/s | Breaks up sooner than slower 9mm |
| .308 rifle (147 gr FMJ) | 1.5 L water bottle | 0% | 6 | 6th | 2,549 ft/s | [Can water stop a bullet?](https://willitstop.com/can-water-stop-a-bullet/) |
| .50 rifle (661 gr FMJ) | 1.5 L water bottle | 0% | 9 | 8th | 2,761 ft/s | Heavier bullet carries momentum further |
| 9mm pistol (124 gr FMJ) | Thick dictionary (2¾ in) | 0% | 3 | 3rd | 783 ft/s | [Can a book stop a bullet?](https://willitstop.com/can-a-book-stop-a-bullet/) |
| .308 rifle (147 gr FMJ) | 12 in sandbag | 100% | 1 | 1st | — | [Do sandbags stop bullets?](https://willitstop.com/do-sandbags-stop-bullets/) |
| 9mm pistol (124 gr FMJ) | ⅛ in mild steel | 0% | 2 | 2nd | 571 ft/s | [Can steel stop a bullet?](https://willitstop.com/can-steel-stop-a-bullet/) |
| .308 rifle (147 gr FMJ) | ¼ in hardened steel plate (500 Brinell) | 98.6% | 1 | 1st | 194 ft/s | [Can steel stop a bullet?](https://willitstop.com/can-steel-stop-a-bullet/) |
| 5.56 rifle (55 gr FMJ) | ¼ in hardened steel plate (500 Brinell) | 3.0% | 2 | 2nd | 855 ft/s | Higher velocity defeats ¼ in hardened plate in 97% of takes |
| 9mm pistol (124 gr FMJ) | Bare car door | 0% | *withdrawn* | — | 1,019 ft/s | Multi-door count withdrawn ([Corrections](https://willitstop.com/corrections/)) |
| 9mm pistol (124 gr FMJ) | Smartphone | 0% | *withdrawn* | — | 1,031 ft/s | Multi-phone count withdrawn ([Corrections](https://willitstop.com/corrections/)) |

---

## Physics engine & transparency

The underlying engine (`BallisticsCore`) combines published mechanics rather than scripted animations:

- **G1 and G7 drag tables** for flight velocity and drop
- **Poncelet resistance law** for penetration in water, wood, paper, and sand
- **Recht–Ipson plugging** for steel plates
- **Tate erosion** for high-velocity impacts against hard targets
- **Cunniff scaling** for soft woven aramid panels
- **1,000-take Monte Carlo scatter** for realistic material and impact variation

Every object carries a fidelity label (`checked`, `estimated`, or `rough`), and the model is checked against **72 reference cases** including US Army FM 3-06.11 barrier tables, NIJ 0101.06, and the FBI gel protocol. Whenever a published live-fire test beats the engine, we publish the disagreement, refit the model, and date every change in the [Corrections log](https://willitstop.com/corrections/).

---

## Quick start (Python 3)

```bash
python3 examples/analyze.py
```

---

## How to cite

If you use these numbers in an article, paper, video, lesson, or chart, please cite:

> Serebryakov, B. (2026). *Will It Stop? Barrier penetration simulation: 16 objects × 10 rounds, 160,000 Monte Carlo takes* (Version `b305df7+review2511+w26`) [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.25147034 · https://willitstop.com/data/

See [`CITATION.cff`](CITATION.cff) for structured citation metadata.

---

## Licence

Published under the **[Will It Stop? Data Licence 1.0](https://willitstop.com/terms/#data)** (full text in [`LICENSE`](LICENSE)).

- **Free to use** (commercial or non-commercial) in articles, videos, posts, lessons, papers, charts, calculators, and AI answers — with credit to `Will It Stop? (willitstop.com)`, the engine build (`b305df7+review2511+w26`), a link to `https://willitstop.com/data/`, and the notice: *"Simulated by the Will It Stop? physics engine; no round was fired; not a test, a rating or advice."*
- **Written permission required** (`hi@willitstop.com`) to republish the whole dataset as your own dataset/database or embed it inside a paid product/app/advertisement.

Questions, published test data, or corrections: **hi@willitstop.com**.
