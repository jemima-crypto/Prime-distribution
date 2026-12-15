# Prime-distribution
Computational investigation of prime number distribution, contrasting the local unpredictability of prime gaps with the large-scale logarithmic order of the Prime Number Theorem

# What It Is About
Prime-distribution is a Python computational mathematics project that investigates the contrast between the local randomness of individual prime numbers and their large-scale asymptotic order. It computes consecutive prime gaps across the first 300 primes alongside the prime-counting function π(x) up to x = 100,000, comparing the true count against Gauss and Legendre's x / ln(x) approximation from the Prime Number Theorem.

# Why I Built It
In class, I asked my teacher whether prime numbers follow a pattern, and he told me they don't. That made me curious about how something in mathematics could have no simple rule—or whether there was at least a way to estimate where primes appear. That question sparked this investigation: using code to test whether prime numbers are truly chaotic up close while still following a predictable statistical curve at large scales.

# Key Findings & Features
• Local Unpredictability (Prime Gaps): Plots consecutive differences between primes for the first 300 primes, illustrating jagged, irregular jumps (including gaps up to 34) with no simple deterministic formula.
• Global Order (Prime Number Theorem): Compares the exact prime count π(x) against the continuous approximation x / ln(x) up to 100,000, demonstrating how the overall density of primes smooths out at scale.
• Algorithmic Prime Generation: Generates and analyses prime sequences up to 100,000 in Python using numpy and matplotlib.

# Tech Stack
• Language: Python 3
• Libraries: numpy, matplotlib
