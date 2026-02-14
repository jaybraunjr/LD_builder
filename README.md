# LD Builder

A small Python package to generate simple lipid droplet coordinates.

## Install

```bash
pip install -e .
```

## Usage

### Python API

```python
from ld_builder import make_lipid_droplets

droplets = make_lipid_droplets(5, seed=42)
for droplet in droplets:
    print(droplet)
```

### CLI

```bash
ld-builder 3 --seed 7
```

Example output:

```text
# x y z radius
3.238 1.508 6.509 0.258
5.359 3.657 0.580 0.606
0.375 4.336 0.699 0.273
```
