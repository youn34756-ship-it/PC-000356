"""Generate the registered projector certificate and test the sharp rank bound."""

import argparse
from itertools import product
import json
from math import gcd
from pathlib import Path


LENGTH = 12
DIMENSION = 1 << LENGTH
MASK = DIMENSION - 1
ORDERS = (1, 2, 3, 4, 6, 12)
MOBIUS = {1: 1, 2: -1, 3: -1, 4: 0, 6: 1, 12: 0}
PRIME = 97
ROOT = 6  # Primitive twelfth root in F_97.
PULSE_COEFFICIENTS = (-12, 16, -16, -4, -13, 11, 8, 10, 4, -7, -14, 11, -19, 4, 7, 18)


def rotate(state, steps=1):
    return ((state << steps) | (state >> (LENGTH - steps))) & MASK


def parity(state):
    return (-1) ** state.bit_count()


def kick(state):
    walls = (state ^ rotate(state)).bit_count()
    return (-1) ** ((LENGTH // 4 - walls // 2) % 2)


def ramanujan(order, shift):
    return sum(d * MOBIUS[order // d] for d in ORDERS if gcd(order, shift) % d == 0)


def certificate():
    sectors = []
    for order in ORDERS:
        for sign in (1, -1):
            terms = []
            for r in range(LENGTH):
                value = ramanujan(order, r)
                if value:
                    terms.extend(([r, 0, 0, 0, value], [r, 1, 0, 0, sign * value]))
            sectors.append({"denominator": 2 * LENGTH, "terms": terms})
    return {"sectors": sectors}


def pauli_orbits():
    orbits = set()
    for word in product("IXYZ", repeat=3):
        if sum(letter in "XY" for letter in word) % 2 == 0:
            continue
        orbits.add(tuple(sorted({
            tuple(sorted(((r + sign * j) % LENGTH, letter)
                         for j, letter in enumerate(word) if letter != "I"))
            for r in range(LENGTH) for sign in (1, -1)
        })))
    return sorted(orbits)


def pulse_terms(coefficients):
    imaginary = pow(ROOT, LENGTH // 4, PRIME)
    assert imaginary * imaginary % PRIME == PRIME - 1
    orbits = pauli_orbits()
    assert len(coefficients) == len(orbits)
    for coefficient, orbit in zip(coefficients, orbits):
        for word in orbit:
            flip = sum(1 << site for site, letter in word if letter in "XY")
            phase = sum(1 << site for site, letter in word if letter in "YZ")
            power = sum(letter == "Y" for _, letter in word)
            yield flip, phase, coefficient * pow(imaginary, power, PRIME) % PRIME


def translation_orbits():
    representative = [-1] * DIMENSION
    powers = [0] * DIMENSION
    lengths = {}
    for state in range(DIMENSION):
        if representative[state] >= 0:
            continue
        x = state
        r = 0
        while representative[x] < 0:
            representative[x] = state
            powers[x] = r
            r += 1
            x = rotate(x)
        lengths[state] = r
    return representative, powers, lengths


def rank(matrix):
    if not matrix:
        return 0
    width = len(matrix[0])
    pivot_count = 0
    for col in range(width):
        pivot = next((i for i in range(pivot_count, len(matrix)) if matrix[i][col]), None)
        if pivot is None:
            continue
        matrix[pivot_count], matrix[pivot] = matrix[pivot], matrix[pivot_count]
        leading = matrix[pivot_count]
        inverse = pow(leading[col], -1, PRIME)
        tail = leading[col + 1:]
        for row in matrix[pivot_count + 1:]:
            if row[col]:
                multiple = row[col] * inverse % PRIME
                row[col] = 0
                row[col + 1:] = [(x - multiple * y) % PRIME
                                  for x, y in zip(row[col + 1:], tail)]
        pivot_count += 1
        if pivot_count == len(matrix):
            break
    return pivot_count


def compressed_ranks(coefficients):
    assert pow(ROOT, LENGTH, PRIME) == 1
    assert all(pow(ROOT, order, PRIME) != 1 for order in ORDERS[:-1])
    representative, powers, lengths = translation_orbits()
    actions = {}
    terms = list(pulse_terms(coefficients))
    for state in lengths:
        if parity(state) != -1:
            continue
        actions[state] = [
            (representative[state ^ flip], powers[state ^ flip], value * parity(state & phase))
            for flip, phase, value in terms if kick(state ^ flip) == kick(state)
        ]
    report = []
    for d in (1, -1):
        sectors = []
        for k in range(LENGTH):
            eligible = [state for state, length in lengths.items()
                        if kick(state) == d and k * length % LENGTH == 0]
            rows = {state: i for i, state in enumerate(s for s in eligible if parity(s) == 1)}
            cols = [s for s in eligible if parity(s) == -1]
            phases = [pow(ROOT, k * r, PRIME) for r in range(LENGTH)]
            # Store the transpose. Each vector listed here is the image of one
            # odd-parity basis vector in the even-parity momentum basis.
            transpose = [[0] * len(rows) for _ in cols]
            for row, state in zip(transpose, cols):
                for target, power, value in actions[state]:
                    i = rows.get(target)
                    if i is not None:
                        row[i] = (row[i] + value * phases[power]) % PRIME
            sectors.append({"momentum": k, "even": len(rows), "odd": len(cols),
                            "rank": rank(transpose)})
        dimension = sum(sector["even"] + sector["odd"] for sector in sectors)
        total_rank = sum(sector["rank"] for sector in sectors)
        report.append({"kick": d, "dimension": dimension, "rank": total_rank,
                       "nullity_upper_bound": dimension - 2 * total_rank, "sectors": sectors})
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-certificate", type=Path)
    args = parser.parse_args()
    if args.write_certificate:
        args.write_certificate.write_text(json.dumps(certificate(), separators=(",", ":")) + "\n",
                                          encoding="utf-8")
    report = compressed_ranks(PULSE_COEFFICIENTS)
    assert [(row["kick"], row["dimension"], row["rank"]) for row in report] == [
        (1, 2112, 998), (-1, 1984, 940),
    ]
    print(json.dumps({"coefficients": PULSE_COEFFICIENTS, "rank_report": report}))


if __name__ == "__main__":
    main()
