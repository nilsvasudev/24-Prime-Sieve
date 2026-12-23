#!/usr/bin/env python3
"""
Sutra-24: Deterministic Nothing-Up-My-Sleeve (NUMS) Safe-Prime Generator
via Dual-Discriminant Quadratic Polynomials on Mod-24 Primorial Wheels.
Author: Wesley Nielsen (nilswes.dev@proton.me)
"""

import argparse
import math
import random
import time


def small_primes(limit: int) -> list[int]:
    sieve = [True] * (limit + 1)
    sieve[0:2] = [False, False]
    for i in range(2, int(limit**0.5) + 1):
        if sieve[i]:
            sieve[i * i : limit + 1 : i] = [False] * len(range(i * i, limit + 1, i))
    return [i for i, ok in enumerate(sieve) if ok]


def is_probable_prime(n: int, rounds: int = 24) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == p:
            return True
        if n % p == 0:
            return False

    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1

    for _ in range(rounds):
        a = random.randrange(2, n - 2)
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def build_sutra24_constant(bits: int, bound: int) -> tuple[int, int, float]:
    t0 = time.perf_counter()
    primes = [r for r in small_primes(bound) if r >= 5]

    moduli = [24]
    residues = [17]

    for r in primes:
        chosen = None
        for c_r in range(r):
            dp = (1 - 4 * c_r) % r
            dq = (5 - 4 * c_r) % r
            if dp != 0 and dq != 0:
                if pow(dp, (r - 1) // 2, r) == r - 1 and pow(dq, (r - 1) // 2, r) == r - 1:
                    chosen = c_r
                    break
        if chosen is not None:
            moduli.append(r)
            residues.append(chosen)

    M = 1
    for m in moduli:
        M *= m

    c0 = 0
    for m, c_m in zip(moduli, residues):
        Mi = M // m
        inv = pow(Mi, -1, m)
        c0 = (c0 + c_m * Mi * inv) % M

    target = 1 << (bits - 1)
    if c0 < target:
        k = (target - c0 + M - 1) // M
        c = c0 + k * M
    else:
        c = c0

    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    return c, M, elapsed_ms


def find_safe_prime(bits: int, bound: int) -> None:
    c, M, setup_ms = build_sutra24_constant(bits, bound)
    print(f"[Sutra-24] Target: {bits}-bit NUMS safe prime | Sieve bound B={bound}")
    print(f"[Sutra-24] Primorial M bit-length: {M.bit_length()} bits | CRT setup: {setup_ms:.2f} ms")

    t0 = time.perf_counter()
    n = 0
    while True:
        p = n * n + n + c
        q = (p - 1) // 2
        if is_probable_prime(q) and is_probable_prime(p):
            search_s = time.perf_counter() - t0
            print(f"\n[FOUND] Safe prime located at step n = {n:,} ({search_s:.3f} s)")
            print(f"p ({p.bit_length()} bits) = {hex(p)}")
            print(f"q ({q.bit_length()} bits) = {hex(q)}")
            return
        n += 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Sutra-24 Deterministic NUMS Safe-Prime Generator")
    parser.add_argument("--bits", type=int, default=512, help="Target bit-length of safe prime p (default: 512)")
    parser.add_argument("--bound", type=int, default=251, help="Small prime sieve bound B (default: 251)")
    args = parser.parse_args()
    find_safe_prime(args.bits, args.bound)
