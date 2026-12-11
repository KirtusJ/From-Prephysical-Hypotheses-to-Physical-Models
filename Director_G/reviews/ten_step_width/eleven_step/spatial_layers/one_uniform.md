# Four individual layers must vary in any seven-bit eleven-step register

In the B5 sharp positive-rail walk with arbitrary static real site potentials, any seven-bit register that gives the classical counts at each terminal vertex at tick 11 must vary across space on **each of layers 3, 4, 5 and 7**. Each exclusion allows arbitrary plaquette fluxes at every other layer. The 70-case four-layer result imposes a separate condition on the total number of layers that vary. [Walk and terminal law](../README.md) · [Parity-symmetric width calculation](../parity.md)

For each tested layer s, retain one independent binary coordinate for every plaquette outside s. All fluxes on s share one coordinate. This gives 45−(s−1) input coordinates, with each coordinate free to map to any output word. In particular a uniform layer can carry a nonzero word. Fold the exact 16,690 terminal signed Fourier equations and the 5,144 implied earlier position equations by XORing the coordinates identified at s. The earlier equations follow by summing the two last-tick child-rail equations, which the checker verifies before each group of trials.

For each of the four exclusions there is an eight-dimensional binary subspace on which a passing output map must be injective. The archive gives eight independent generators per case. Boolean integer bounds on individual rows rule out collisions on most of the 255 nonzero directions of the subspace. Each saved tree accounts for another direction. At an imbalanced row, every possible kernel extension must supply an opposite-sign term, and a leaf shows that all compatible choices together supply too little. The checker validates the row coefficients, every branch and the rank. A seven-bit map has a nontrivial kernel on every eight-dimensional subspace, which contradicts the exclusions. [Proof data](one_uniform_trees.json) · [Independent tree routine](../verify_kernels.py)

| Uniform layer | Folded coordinates | Active masks | Excluded by integer closure | Flat directions excluded by closure | Additional trees | Tree nodes |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 43 | 22,988 | 14,988 | 229 | 26 | 106 |
| 4 | 42 | 22,448 | 14,224 | 217 | 38 | 234 |
| 5 | 41 | 22,494 | 13,847 | 183 | 72 | 157 |
| 7 | 39 | 22,251 | 14,465 | 231 | 24 | 80 |

Among the 70 choices of four varying layers, 69 omit at least one required layer. For the remaining choice {3,4,5,7}, run `python -IB check_four.py --case 3 4 5 7`. Its exclusion proves that a fifth layer must vary. [Four-layer checker](check_four.py) · [Four-layer proof data](four_layer_bases.json)

The bounded single-layer search tested all s = 2 through 9. For layers 2, 6, 8, and 9, the four tested eight-dimensional subspaces gave no decision. The subsequent unrestricted proof excludes seven bits in every case. Since the eight-bit construction can place all its spatial variation on any of layers 3, 5, 7 or 9, the minimum with any one layer required to be uniform is **exactly eight**. [Unrestricted proof](unrestricted.md) · [Movable exceptional layer](../movable_layer.md)

## Reproduce the four exclusions

Run ordinary Python with assertions enabled, from this directory. To replay a single case, append for example `--layer 7`. [Verifier](check_one_uniform.py)

```sh
python -IB check_one_uniform.py
```
