"""Command line interface for LD Builder."""

from __future__ import annotations

import argparse

from .droplets import make_lipid_droplets, to_xyz_lines


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Generate random lipid droplets")
    parser.add_argument("count", type=int, help="Number of droplets to create")
    parser.add_argument("--min-radius", type=float, default=0.2)
    parser.add_argument("--max-radius", type=float, default=1.0)
    parser.add_argument(
        "--bounds",
        type=float,
        nargs=3,
        metavar=("X", "Y", "Z"),
        default=(10.0, 10.0, 10.0),
        help="Simulation box dimensions",
    )
    parser.add_argument("--seed", type=int, default=None, help="Optional random seed")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    droplets = make_lipid_droplets(
        args.count,
        min_radius=args.min_radius,
        max_radius=args.max_radius,
        bounds=tuple(args.bounds),
        seed=args.seed,
    )
    print("# x y z radius")
    for line in to_xyz_lines(droplets):
        print(line)


if __name__ == "__main__":
    main()
