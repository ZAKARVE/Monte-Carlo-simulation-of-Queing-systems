"""Scientific plots for experiment results."""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from .experiments import ExperimentResult


def plot_study(results: list[ExperimentResult], output_dir: str | Path) -> list[Path]:
    """Save five metric plots, a theory comparison, and two distributions."""
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    paths: list[Path] = []
    specs = [("mean_waiting_time", "Mean queue waiting time", "Time"),
             ("mean_system_time", "Mean time in system", "Time"),
             ("probability_wait", "Probability an arrival waits", "Probability"),
             ("server_utilization", "Server utilization", "Fraction busy"),
             ("mean_queue_length", "Time-average mean queue length", "Customers")]
    for metric, title, ylabel in specs:
        fig, ax = plt.subplots()
        x = np.array([r.rho for r in results])
        y = np.array([r.comparisons[metric].estimate.mean for r in results])
        lo = np.array([r.comparisons[metric].estimate.ci_low for r in results])
        hi = np.array([r.comparisons[metric].estimate.ci_high for r in results])
        theory = np.array([r.comparisons[metric].theoretical for r in results])
        ax.errorbar(x, y, yerr=np.vstack((y - lo, hi - y)), marker="o", capsize=3,
                    label="Monte Carlo mean and 95% CI")
        ax.plot(x, theory, "--", label="M/M/1 theory")
        ax.set(xlabel="Traffic intensity ρ", ylabel=ylabel, title=title)
        ax.grid(alpha=0.25)
        ax.legend()
        path = out / f"{metric}.png"
        fig.savefig(path, dpi=160, bbox_inches="tight")
        plt.close(fig)
        paths.append(path)
    fig, axes = plt.subplots(1, 5, figsize=(18, 3.8))
    for ax, (metric, title, _) in zip(axes, specs):
        theoretical = np.array([r.comparisons[metric].theoretical for r in results])
        simulated = np.array([r.comparisons[metric].estimate.mean for r in results])
        ax.scatter(theoretical, simulated)
        low = min(float(theoretical.min()), float(simulated.min()))
        high = max(float(theoretical.max()), float(simulated.max()))
        ax.plot([low, high], [low, high], "k--")
        ax.set_title(title, fontsize=8)
        ax.set_xlabel("Theory")
        ax.set_ylabel("Estimate")
    fig.tight_layout()
    path = out / "estimate_vs_theory.png"
    fig.savefig(path, dpi=160, bbox_inches="tight")
    plt.close(fig)
    paths.append(path)
    representative = results[-1].replications[-1]
    fig, ax = plt.subplots()
    ax.hist(representative.waiting_times, bins=60, density=True, alpha=0.75)
    ax.set(xlabel="Waiting time", ylabel="Density", title=f"Waiting-time distribution (ρ={results[-1].rho:g})")
    path = out / "waiting_time_distribution.png"
    fig.savefig(path, dpi=160, bbox_inches="tight")
    plt.close(fig)
    paths.append(path)
    fig, ax = plt.subplots()
    values, counts = np.unique(representative.queue_lengths_at_arrivals, return_counts=True)
    ax.bar(values, counts / counts.sum(), width=0.8)
    ax.set(xlabel="Queue length seen by an arrival", ylabel="Empirical probability",
           title=f"Arrival-seen queue length (ρ={results[-1].rho:g})")
    path = out / "queue_length_distribution.png"
    fig.savefig(path, dpi=160, bbox_inches="tight")
    plt.close(fig)
    paths.append(path)
    return paths
