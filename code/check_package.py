"""Check packaged file integrity and figure-source references without dependencies."""

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    manifest = json.loads((ROOT / 'outputs/FILE_HASHES.json').read_text())
    for name, expected in manifest.items():
        path = ROOT / name
        if not path.is_file() or digest(path) != expected:
            raise SystemExit(f'Missing or changed package file: {name}')
    figures = json.loads((ROOT / 'manuscript/figures/FIGURE_DATA.json').read_text())
    for name, expected in figures['source_sha256'].items():
        if digest(ROOT / name) != expected:
            raise SystemExit(f'Figure source does not match: {name}')
    for i in range(1, 8):
        for extension in ('pdf', 'png', 'svg'):
            paths = list((ROOT / 'manuscript/figures').glob(f'fig{i:02d}_*.{extension}'))
            if len(paths) != 1:
                raise SystemExit(f'Missing or ambiguous figure {i}: {extension}')
    print(f'Package verified: {len(manifest)} files and seven figures.')


if __name__ == '__main__':
    main()
