"""Command-line interface for a single M/M/1 experiment or a utilization study."""

import argparse
from pathlib import Path
from .experiments import METRICS, run_experiment, run_study, write_comparisons
from .visualization import plot_study


def _show(results) -> None:
    print(f"{'rho':>5}  {'metric':<23} {'estimate':>12} {'theory':>12} {'95% CI':>25} {'abs error':>12} {'rel error':>11}")
    for result in results:
        for name in METRICS:
            item = result.comparisons[name]
            e = item.estimate
            print(f"{result.rho:5.2f}  {name:<23} {e.mean:12.6g} {item.theoretical:12.6g} "
                  f"[{e.ci_low:.6g}, {e.ci_high:.6g}] {item.absolute_error:12.5g} "
                  f"{item.relative_error:10.3%}")


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--arrival-rate", type=float, default=4.0)
    parser.add_argument("--service-rate", type=float, default=5.0)
    parser.add_argument("--customers", type=int, default=100_000)
    parser.add_argument("--replications", type=int, default=30)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--warmup", type=int, default=10_000)
    parser.add_argument("--study", action="store_true", help="run the full default rho study")
    parser.add_argument("--rhos", type=float, nargs="+", default=[.2, .4, .6, .8, .9, .95])
    parser.add_argument("--output", type=Path, default=Path("results"))
    args = parser.parse_args(argv)
    if args.study:
        results = run_study(tuple(args.rhos), args.service_rate, args.customers,
                            args.replications, args.seed, args.warmup)
        write_comparisons(results, args.output / "tables" / "mm1_comparison.csv")
        paths = plot_study(results, args.output / "figures")
        print(f"Saved CSV to {args.output / 'tables' / 'mm1_comparison.csv'}")
        print(f"Saved {len(paths)} figures to {args.output / 'figures'}")
        _show(results)
    else:
        if not 0 < args.arrival_rate < args.service_rate:
            parser.error("--arrival-rate must be positive and less than --service-rate")
        result = run_experiment(args.arrival_rate / args.service_rate, args.service_rate,
                                args.customers, args.replications, args.seed, args.warmup)
        _show([result])


if __name__ == "__main__":
    main()
