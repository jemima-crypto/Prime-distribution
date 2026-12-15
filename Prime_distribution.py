import math
import matplotlib.pyplot as plt


def sieve_of_eratosthenes(limit: int) -> list[int]:
    """Generate all prime numbers up to `limit` efficiently."""
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False
    for p in range(2, int(math.isqrt(limit)) + 1):
        if is_prime[p]:
            for multiple in range(p * p, limit + 1, p):
                is_prime[multiple] = False
    return [num for num, prime in enumerate(is_prime) if prime]


def analyze_modular_structure(primes: list[int]) -> dict[str, int]:
    """Check how primes > 3 distribute across 6k - 1 and 6k + 1 residue classes."""
    counts = {"6k - 1 (mod 6 == 5)": 0, "6k + 1 (mod 6 == 1)": 0, "Other": 0}
    for p in primes:
        if p <= 3:
            continue
        if p % 6 == 5:
            counts["6k - 1 (mod 6 == 5)"] += 1
        elif p % 6 == 1:
            counts["6k + 1 (mod 6 == 1)"] += 1
        else:
            counts["Other"] += 1
    return counts


def analyze_prime_gaps(primes: list[int]) -> tuple[list[int], int, int]:
    """Calculate gaps between consecutive primes and track twin primes & max gap."""
    gaps = [primes[i + 1] - primes[i] for i in range(len(primes) - 1)]
    twin_primes = sum(1 for g in gaps if g == 2)
    max_gap = max(gaps)
    return gaps, twin_primes, max_gap


def compare_prime_number_theorem(limit: int, primes: list[int]) -> None:
    """Compare exact prime count pi(x) with Gauss's approximation x / ln(x)."""
    print(f"\n{'x':>10} | {'Actual pi(x)':>14} | {'x / ln(x)':>14} | {'Ratio pi(x)/(x/ln x)':>20}")
    print("-" * 66)
    prime_set = set(primes)
    running_count = 0
    checkpoints = {10**k for k in range(1, int(math.log10(limit)) + 1)}

    for x in range(2, limit + 1):
        if x in prime_set:
            running_count += 1
        if x in checkpoints:
            approx = x / math.log(x)
            ratio = running_count / approx
            print(f"{x:>10,} | {running_count:>14,} | {approx:>14,.1f} | {ratio:>20.4f}")


def plot_order_vs_randomness(limit: int, primes: list[int], gaps: list[int]) -> None:
    """Visualize local unpredictability (gaps) alongside global order (density)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

    # Plot 1: Local prime gaps (apparent randomness)
    sample_size = min(300, len(gaps))
    ax1.plot(range(1, sample_size + 1), gaps[:sample_size], linewidth=0.9, color="#1f77b4")
    ax1.set_title("Local Unpredictability: First 300 Prime Gaps")
    ax1.set_xlabel("Prime Index (n)")
    ax1.set_ylabel("Gap: p(n+1) - p(n)")
    ax1.grid(True, alpha=0.3)

    # Plot 2: Global order via Prime Number Theorem
    x_vals = list(range(10, limit + 1, max(1, limit // 500)))
    pi_vals = []
    idx = 0
    for x in x_vals:
        while idx < len(primes) and primes[idx] <= x:
            idx += 1
        pi_vals.append(idx)

    pnt_vals = [x / math.log(x) for x in x_vals]

    ax2.plot(x_vals, pi_vals, label="Actual Prime Count π(x)", color="#2ca02c", linewidth=2)
    ax2.plot(x_vals, pnt_vals, label="x / ln(x) Approximation", color="#d62728", linestyle="--", linewidth=2)
    ax2.set_title("Global Order: Prime Counting Function vs. x / ln(x)")
    ax2.set_xlabel("x")
    ax2.set_ylabel("Number of Primes ≤ x")
    ax2.legend()
    ax2.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig("prime_order_vs_randomness.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    UPPER_LIMIT = 100_000
    primes = sieve_of_eratosthenes(UPPER_LIMIT)
    gaps, twin_primes, max_gap = analyze_prime_gaps(primes)
    mod_counts = analyze_modular_structure(primes)

    print(f"Total primes up to {UPPER_LIMIT:,}: {len(primes):,}")
    print(f"Twin prime pairs (gap = 2): {twin_primes:,}")
    print(f"Largest prime gap up to {UPPER_LIMIT:,}: {max_gap}")
    print("\nModular Structure for Primes > 3:")
    for label, count in mod_counts.items():
        print(f"  {label}: {count:,}")

    compare_prime_number_theorem(UPPER_LIMIT, primes)
    plot_order_vs_randomness(UPPER_LIMIT, primes, gaps)