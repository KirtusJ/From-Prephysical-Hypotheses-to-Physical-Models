"""Check the eight-dimensional obstructions for individual uniform spatial layers."""
import argparse
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from check_parity import fold_system, physical_system, plaquettes
from row_probe import fixed_point
from verify_kernels import check_tree, span


def check(item, physical):
    layer = item["layer"]
    classes = [(s, 0 if s == layer else y) for s, y in plaquettes(11)]
    # Every other plaquette retains its own coordinate.
    assert len(set(classes)) == 45 - (layer - 1)
    rows, masks, _ = fold_system(physical, classes)
    assert len(masks) == item["columns"]
    forbidden, _ = fixed_point(rows, masks)
    assert len(forbidden) == item["closure"]
    reduced = [dict(r) for r in sorted({tuple(sorted((m, a) for m, a in row.items()
                                                      if m not in forbidden))
                                          for row in rows} - {()})]
    basis = item["basis"]
    assert len(basis) == 8
    target = span(basis) - {0}
    assert len(target) == 255
    original = len(target & forbidden)
    nodes = 0
    for mask, tree in item["trees"]:
        assert mask in masks and mask not in forbidden
        nodes += check_tree(tree, {0, mask}, reduced, forbidden)
        forbidden.add(mask)
    assert target <= forbidden and nodes == item["nodes"]
    print(f"Uniform layer {layer}: {original}/255 by integer closure, "
          f"{len(item['trees'])} trees, {nodes} nodes. Rank at least 8.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    items = json.loads((HERE / "one_uniform_trees.json").read_text(encoding="utf-8"))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--layer", type=int, choices=[x["layer"] for x in items])
    requested = parser.parse_args().layer
    physical = physical_system()
    for item in items:
        if requested is None or item["layer"] == requested:
            check(item, physical)
