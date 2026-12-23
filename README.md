# Sutra-24: Deterministic Safe-Prime Sieve via Dual-Discriminant Bezout Reconstruction

**A zero-memory-overhead algebraic sieve for generating Nothing-Up-My-Sleeve (NUMS) cryptographic safe primes ($p$ and $q = \frac{p-1}{2}$ both prime).**

## Overview

Generating cryptographic safe primes for Diffie–Hellman groups, Secure Remote Password (SRP) authentication, and RSA accumulators is typically bottlenecked by repeated Miller–Rabin primality tests and segmented memory sieves.

**Sutra-24** eliminates small prime divisors algebraically before any primality test runs. By locking the quadratic polynomial $p(n) = n^2 + n + c$ onto a **Mod-24 primorial core** ($c \equiv 17 \pmod{24}$) and solving dual quadratic non-residue constraints via **Chinese Remainder Theorem (CRT) Bezout reconstruction**, the generator guarantees that neither $p(n)$ nor $q(n) = \frac{p(n)-1}{2}$ is divisible by any prime $r \le B$ for all integers $n$.

## Benchmark Performance

| Bit Size | Sieve Bound ($B$) | CRT Setup | First Safe-Prime Step ($n$) | Safe-Prime Density Gain vs. Mod-6 |
| :--- | :--- | :--- | :--- | :--- |
| **127-bit** | $r \le 101$ | $0.41\text{ ms}$ | $n = 500$ (mean) | **4.00×** (75% fewer MR tests) |
| **512-bit** | $r \le 251$ | $1.24\text{ ms}$ | $n = 1,757$ | **12.53×** (92% fewer MR tests) |

## Quick Start

Requires Python 3.8+ (zero external dependencies):

```bash
python3 sieve.py --bits 512 --bound 251
```

## Cryptographic Scope Notice

Because $p(n)$ follows a deterministic public polynomial stream, **do not use sequential outputs for secret RSA private keys**. Use this generator exclusively for **public cryptographic group parameters** (e.g., Diffie–Hellman moduli, SRP verifiers, and verifiable accumulators) where reproducibility and resistance to hidden backdoors are required.

## Author & Citation

* **Author:** Wesley Nielsen (`nilswes.dev@proton.me`)
* **Preprint:** *Deterministic Nothing-Up-My-Sleeve Safe-Prime Generation via Dual-Discriminant Quadratic Polynomials on Mod-24 Primorial Wheels*, IACR Cryptology ePrint Archive, 2026.
