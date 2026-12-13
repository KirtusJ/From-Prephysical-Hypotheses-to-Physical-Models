# Six and seven unrestricted spatial layers

The intermediate certificates below establish what the layer restrictions alone required on the way to the [unrestricted exact width of eight](unrestricted.md). All cases use the eleven-tick B5 vertex law and seven-bit write-only XOR registers. The [single-uniform-layer result](one_uniform.md) independently covers any family that makes layer 3, 4, 5 or 7 uniform. This leaves six choices of six unrestricted layers and four choices of seven unrestricted layers to test.

| Unrestricted layers | Certified RUP additions |
| --- | ---: |
| 2, 3, 4, 5, 6, 7 | 21 |
| 2, 3, 4, 5, 7, 8 | 432 |
| 2, 3, 4, 5, 7, 9 | 1 |
| 3, 4, 5, 6, 7, 8 | 121 |
| 3, 4, 5, 6, 7, 9 | 23 |
| 3, 4, 5, 7, 8, 9 | 649 |
| All except 2 | 3,149 |
| All except 6 | 52,076 |
| All except 8 | 20,510 |
| All except 9 | 7,048 |
| All eight multi-plaquette layers | 17,200 |

For each case the replay checks a seven-dimensional forbidden subspace before fixing its output basis. The first three six-layer rows use their own folded equation closure alone. The other cases also project globally proved forbidden masks, with the supporting arithmetic checked before projection. Most certificates require exact truth tables only for rows with at most five terms. The single-uniform case at layer 2 and the full system use the stronger necessary encoding described in the [unrestricted proof](unrestricted.md). The one-addition case has an empty source clause because one upper signature has all 128 possible images blocked.

Running the command below checks all eleven listed certificates. A case can also be selected by giving its unrestricted layers after `--case`. The flag `--emit-cnf replay` writes exact inputs for the upstream C lrat-check. All eleven final chains were independently accepted on regenerated, byte-identical DIMACS inputs. Deleting the final contradiction from a nontrivial chain was rejected. [Checker](check_higher.py) · [Case metadata](higher_layer_cases.json) · [LRAT files](higher_layer_proofs)

~~~sh
python -IB check_higher.py --workers 3
~~~
