"""Plot individual and overlaid sound absorption curves for polypropylene."""

import argparse
import csv
import math
from pathlib import Path

from matplotlib.figure import Figure
from matplotlib.ticker import AutoMinorLocator


def read_curve(path):
    points = {}
    with path.open(encoding="utf-8-sig", newline="") as source:
        rows = csv.DictReader(source)
        required = {"frequency_hz", "alpha"}
        if not required.issubset(rows.fieldnames or []):
            raise ValueError(f"{path}: expected CSV columns frequency_hz and alpha")

        for row in rows:
            try:
                frequency = float(row["frequency_hz"])
                alpha = float(row["alpha"])
            except (TypeError, ValueError) as error:
                raise ValueError(f"{path}:{rows.line_num}: expected numeric data") from error
            if frequency <= 0 or not all(map(math.isfinite, (frequency, alpha))):
                raise ValueError(f"{path}:{rows.line_num}: expected positive frequency and finite values")
            if frequency in points:
                raise ValueError(f"{path}:{rows.line_num}: duplicate frequency {frequency:g} Hz")
            points[frequency] = alpha

    if len(points) < 2:
        raise ValueError(f"{path}: at least two frequency points are required")
    return sorted(points.items())


def demo_curves():
    frequencies = range(250, 3001)
    resin = [(hz, 0.15 + 0.52 * math.exp(-((hz - 1300) / 610) ** 2)) for hz in frequencies]
    recycle = [(hz, 0.12 + 0.64 * math.exp(-((hz - 2200) / 850) ** 2)) for hz in frequencies]
    return resin, recycle


def save_plots(resin, recycle, output_dir, demo):
    resin_series = ("Polypropylene Resin", "#145a92", "-", resin)
    recycle_series = ("Polypropylene Recycle", "#a64712", "--", recycle)
    x_min = min(resin[0][0], recycle[0][0])
    x_max = max(resin[-1][0], recycle[-1][0])
    x_padding = (x_max - x_min) * 0.025
    values = [alpha for _, alpha in resin + recycle]
    y_limits = min(0.0, min(values)), max(1.0, max(values))

    plots = (
        ("pp_resin", resin_series[0], (resin_series,)),
        ("pp_recycle", recycle_series[0], (recycle_series,)),
        ("pp_comparison", "Polypropylene Resin vs. Recycle", (resin_series, recycle_series)),
    )

    output_dir.mkdir(parents=True, exist_ok=True)
    for filename, title, series in plots:
        figure = Figure(figsize=(8, 4.8), constrained_layout=True)
        axes = figure.subplots()
        for label, color, style, points in series:
            hz, alpha = zip(*points)
            axes.plot(hz, alpha, label=label, color=color, linestyle=style,
                      linewidth=2, marker="o" if len(points) <= 25 else None, markersize=3)
        axes.set(title=title, xlabel="Frequency (Hz)",
                 ylabel="Sound absorption coefficient (α)",
                 xlim=(max(0, x_min - x_padding), x_max + x_padding), ylim=y_limits)
        axes.xaxis.set_minor_locator(AutoMinorLocator(5))
        axes.yaxis.set_minor_locator(AutoMinorLocator(2))
        axes.set_axisbelow(True)
        axes.grid(which="major", color="#b7c1cb", linestyle=":", linewidth=0.8)
        axes.grid(which="minor", color="#e5eaf0", linewidth=0.5)
        if len(series) == 2:
            axes.legend(loc="best")
        if demo:
            figure.suptitle("SIMULATED DATA · 1 Hz STEP", color="#90431e", fontsize=10)
            filename += "_demo"
        destination = output_dir / f"{filename}.png"
        figure.savefig(destination, dpi=300)
        print(destination)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--resin", type=Path, help="Resin CSV with frequency_hz and alpha columns")
    parser.add_argument("--recycle", type=Path, help="Recycle CSV with frequency_hz and alpha columns")
    parser.add_argument("--demo", action="store_true", help="Use clearly labeled illustrative data")
    parser.add_argument("--output-dir", type=Path, default=Path("reports/figures"))
    args = parser.parse_args()

    if args.demo and (args.resin or args.recycle):
        parser.error("--demo cannot be combined with CSV inputs")
    if not args.demo and not (args.resin and args.recycle):
        parser.error("provide both --resin and --recycle, or use --demo")

    try:
        resin, recycle = demo_curves() if args.demo else (read_curve(args.resin), read_curve(args.recycle))
        save_plots(resin, recycle, args.output_dir, args.demo)
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(2, f"Error: {error}\n")


if __name__ == "__main__":
    main()
