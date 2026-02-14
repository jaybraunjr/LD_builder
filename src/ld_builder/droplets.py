"""Core lipid droplet generation utilities."""

from __future__ import annotations

from dataclasses import dataclass
from random import Random
from typing import Iterable, List, Tuple


@dataclass(frozen=True)
class Droplet:
    """Represents a single lipid droplet in 3D space."""

    x: float
    y: float
    z: float
    radius: float


def _random_point(rng: Random, bounds: Tuple[float, float, float]) -> Tuple[float, float, float]:
    return (
        rng.uniform(0.0, bounds[0]),
        rng.uniform(0.0, bounds[1]),
        rng.uniform(0.0, bounds[2]),
    )


def make_lipid_droplets(
    count: int,
    *,
    min_radius: float = 0.2,
    max_radius: float = 1.0,
    bounds: Tuple[float, float, float] = (10.0, 10.0, 10.0),
    seed: int | None = None,
) -> List[Droplet]:
    """Generate random lipid droplets.

    Args:
        count: Number of droplets to generate.
        min_radius: Minimum droplet radius.
        max_radius: Maximum droplet radius.
        bounds: Maximum x/y/z coordinate values.
        seed: Optional random seed for reproducibility.

    Returns:
        A list of generated droplets.
    """

    if count < 0:
        raise ValueError("count must be >= 0")
    if min_radius <= 0 or max_radius <= 0:
        raise ValueError("radius values must be > 0")
    if min_radius > max_radius:
        raise ValueError("min_radius must be <= max_radius")
    if any(axis <= 0 for axis in bounds):
        raise ValueError("all bounds must be > 0")

    rng = Random(seed)
    droplets: List[Droplet] = []
    for _ in range(count):
        x, y, z = _random_point(rng, bounds)
        droplets.append(
            Droplet(x=x, y=y, z=z, radius=rng.uniform(min_radius, max_radius))
        )
    return droplets


def to_xyz_lines(droplets: Iterable[Droplet]) -> List[str]:
    """Serialize droplets to simple line-based text."""
    return [f"{d.x:.3f} {d.y:.3f} {d.z:.3f} {d.radius:.3f}" for d in droplets]
