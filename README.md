# Non-Binary DNA Deletion Codes & C6-Free Turán Bounds

Constructive lower bounds, exact LP relaxation upper bounds (HiGHS), and independently verified witness datasets for under-explored non-binary deletion-correcting codes and extremal $C_6$-free graphs.

**Author:** Md Mushfiqur Rahim  
**Verification:** Every entry in `data/discoveries.json` passes `python verify.py` with `0` collisions / `0` 6-cycles.

---

## 1. Non-Binary 2- & 3-Deletion-Correcting Codes $D_q(n, t_{\text{del}})$

| Code | Alphabet ($q$) | Length ($n$) | Deletions ($t$) | Helberg Max Coset | Verified Lower Bound | HiGHS LP Upper Bound | Notes |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| $D_4(6, t=2)$ | 4 (DNA) | 6 | 2 | 4 (`M=3337`) | **28** (`7.0x`) | 33 (`33.33`) | Beats `>= 20` literature (+40%) & Helberg (`+24`) |
| $D_4(7, t=2)$ | 4 (DNA) | 7 | 2 | 5 (`M=12652`) | **59** (`11.8x`) | 87 (`87.65`) | Beats Helberg (`+54`) |
| $D_4(8, t=2)$ | 4 (DNA) | 8 | 2 | 6 (`M=47968`) | **129** (`21.5x`) | — | Beats Helberg (`+123`) |
| $D_4(9, t=2)$ | 4 (DNA) | 9 | 2 | 8 (`M=181861`) | **335** (`41.88x`) | — | Beats Helberg (`+327`) |
| $D_4(8, t=3)$ | 4 (DNA) | 8 | 3 | 4 (`M=61705`) | **25** (`6.25x`) | — | Beats Helberg (`+21`) |
| $D_4(9, t=3)$ | 4 (DNA) | 9 | 3 | 4 (`M=243820`) | **47** (`11.75x`) | — | Beats Helberg (`+43`) |
| $D_3(8, t=2)$ | 3 (Ternary) | 8 | 2 | 5 (`M=3861`) | **38** (`7.6x`) | 57 (`57.12`) | Beats Helberg (`+33`) |
| $D_3(9, t=2)$ | 3 (Ternary) | 9 | 2 | 7 (`M=10549`) | **75** (`10.71x`) | — | Beats Helberg (`+68`) |
| $D_3(10, t=3)$ | 3 (Ternary) | 10 | 3 | 4 (`M=49059`) | **28** (`7.0x`) | — | Beats Helberg (`+24`) |

*(Note: A `137`-word codebook for $D_3(10, t=2)$ is also included in `data/discoveries.json` for completeness, though the author's earlier repository `d3-10-5-195` already establishes `195`.)*

---

## 2. Extremal $C_6$-Free Graphs $\mathrm{ex}(n, C_6)$ (Beyond OEIS `A402872` $n=37$)

OEIS `A402872` records exact $\mathrm{ex}(n, C_6)$ values up to $n = 37$ (`95` edges, Brendan McKay). Below are our verified $C_6$-free constructive lower bounds for $n = 37..45$:

| $n$ | Verified $C_6$-Free Edges | Status |
| :---: | :---: | :--- |
| 37 | **95** | Matches McKay's exact `A402872(37) = 95` |
| 38 | **>= 98** | Constructive lower bound (`has_C6 = False`) |
| 39 | **>= 101** | Constructive lower bound (`has_C6 = False`) |
| 40 | **>= 105** | Constructive lower bound (`has_C6 = False`) |
| 41 | **>= 108** | Constructive lower bound (`has_C6 = False`) |
| 42 | **>= 111** | Constructive lower bound (`has_C6 = False`) |
| 43 | **>= 115** | Constructive lower bound (`has_C6 = False`) |
| 44 | **>= 117** | Constructive lower bound (`has_C6 = False`) |
| 45 | **>= 121** | Constructive lower bound (`has_C6 = False`) |

---

## 3. Independent Clean-Room Verification

```bash
python verify.py
```

All 10 deletion codebooks and all 9 $C_6$-free graphs verify with `PASS = True`.
