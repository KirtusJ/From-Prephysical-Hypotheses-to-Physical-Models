"""One experimental sequence from the Semeghini et al. Harvard deposit.

Get data at https://dataverse.harvard.edu/api/access/datafile/{id}; file IDs
are listed below. The parent directory positional argument contains the files.
"""
import argparse
from hashlib import sha256
from pathlib import Path
from urllib.request import Request, urlopen
import numpy as np


FILES = {
    'seq_034_datasummary.npz': (5212228, '34b0c7ffc7c641df5ae7b428da46c630008a8775f64618f8a70ea94744ce9c77'),
    'seq_034_parameter_sweep_data.npz': (5212229, '663a027dd349f0bceb5efb9b15f2588c966201d3c444869def36236ff57340e4'),
    'seq_034_targetarrangement.txt': (5212178, 'd1bd5f3a43e7374805a7e1aca303bd23b0e3757027a426f82c0eb48a8a05ae19'),
    'star_noboundaries.npz': (5212266, '04febbb47312172cb501e86b08a7e38109a5fa60ce30cd339f69160a37e8c4f9'),
    'halfstar_noboundaries.npz': (5212186, 'a5fbacdf1af0e8f7ff63c759d08b840075ff366bee550a9e7df72ce3553a4b0a'),
}


def replay(folder, download):
    if download:
        folder.mkdir(parents=True, exist_ok=True)
    for name, (identifier, digest) in FILES.items():
        path = folder / name
        if download and not path.exists():
            url = f'https://dataverse.harvard.edu/api/access/datafile/{identifier}?format=original'
            request = Request(url, headers={'User-Agent': 'G6-research-replay/1.0'})
            with urlopen(request, timeout=60) as response:
                payload = response.read()
            if sha256(payload).hexdigest() != digest:
                raise ValueError(f'Unexpected download bytes for {name}')
            path.write_bytes(payload)
        if sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f'Unexpected input bytes for {name}')

    # The deposited NumPy file packs a Python dictionary in its data array.
    # Its source hash is checked above before loading this legacy format.
    with np.load(folder / 'seq_034_datasummary.npz', allow_pickle=True,
                 encoding='latin1') as archive:
        data = archive['data'].item()
    positions = data['trap_positions']
    grid = np.loadtxt(folder / 'seq_034_targetarrangement.txt', dtype=bool).T[::-1, ::-1]
    columns = np.searchsorted(np.unique(positions[:, 0]), positions[:, 0])
    rows = np.searchsorted(np.unique(positions[:, 1]), positions[:, 1])
    target = grid[columns, rows]
    shots = data['atoms_present']
    before, after = shots[:, -2, :], shots[:, -1, :]
    assert target.sum() == 219 and shots.shape == (451, 4, 3000)
    good = ((~before[target]).sum(axis=0) <= 6) & (before[~target].sum(axis=0) <= 3)
    occupied = before[target] & ~after[target]
    with np.load(folder / 'seq_034_parameter_sweep_data.npz') as archive:
        detuning = (archive['params'] + .107) / 1.37
    shapes = []
    for name in ('star_noboundaries', 'halfstar_noboundaries'):
        with np.load(folder / (name + '.npz')) as archive:
            shapes.append(archive[name])
    assert shapes[0].shape == (12, 12) and shapes[1].shape == (27, 6)
    print('Delta/Omega   accepted  loop          SE      half          SE   half^2  independent-site-loop')
    for delta, ids in zip(detuning, np.array_split(np.arange(shots.shape[2]), len(detuning))):
        select = ids[good[ids]]
        spin = 1 - 2 * occupied[:, select].astype(int)
        # Compute one mean per shot before estimating the across-shot SEM.
        loop, half = [spin[indices].prod(axis=1).mean(axis=0) for indices in shapes]
        # Counterfactual using products of site means from these same shots.
        independent = spin.mean(axis=1)[shapes[0]].prod(axis=1).mean()
        print(f'{delta:10.6f} {len(select):4d}/300'
              f' {loop.mean():10.6f} {loop.std(ddof=1)/np.sqrt(len(loop)):8.6f}'
              f' {half.mean():10.6f} {half.std(ddof=1)/np.sqrt(len(half)):8.6f}'
              f' {half.mean()**2:8.6f} {independent:10.6f}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    parser.add_argument('--download', action='store_true', help='Fetch the five archived inputs.')
    args = parser.parse_args()
    replay(args.folder, args.download)
