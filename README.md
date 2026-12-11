# PC-356 · Sharp 0/π multiplicities for the 12-spin drive

**Every allowed pulse gives at least 116 eigenvalues at +1 and 104 at −1, counting multiplicity. Both bounds are attained by the same pulse.** The exact minimum number of disjoint 0/π pairs for the registered family is therefore **104**. [Registered problem](https://openrsi.foundation/openrsi-physics/#commons/p/PC-356)

The proof covers the 12-spin family and all its registered perturbations. The broader thermodynamic time-crystal question remains open here.

## Proof and reproduction

The twelve rational dihedral projectors in [`submission/pairing.json`](submission/pairing.json) give the uniform lower bounds. For the upper bounds, the [proof](Proof.md) gives an explicit integer-coefficient pulse direction and uses exact ranks over the field of 97 elements. The recorded [rank calculation](rank_report.json) can be regenerated using only the Python standard library.

```sh
python3 -I verify_exact.py
```

To rerun the official check, download the [original task package](https://huggingface.co/datasets/OpenPhysics-Bench/physics-commons-tasks/tree/main/tasks/PC-000356). From the package's `tests/verifier` directory, run the following command on Linux.

```sh
timeout 30s python3 -I check.py /absolute/path/to/PC-000356/submission
```

The unmodified verifier accepted the certificate under CPython 3.10.12 on Ubuntu 22.04. The rerun took 0.21 seconds including process overhead under a 30-second local cap and returned [level A, milestone L3, score 104](check_output.txt). The SHA-256 of the original `check.py` was `991a719d8348ad8326ed110a2446df9f216b85d8c856273e94e85db5f70ef4da`.

The supplementary Lean file independently recomputes every signed trace and the index bounds from the twelve-bit configurations. `lean TraceCounts.lean` under Lean 4.35.0 took 52.60 seconds. The theorem `PC356.indexBounds` depends only on `propext`. [Lean output](lean_audit.txt)

## Attribution

Jing-Hong Han · College of Science, China Agricultural University (中国农业大学理学院)

OpenAI Codex assisted with the symmetry decomposition, rank construction, implementation, and verification. [Work log](log.md) · [Redacted trajectory excerpt](trace/codex-pc356.jsonl)

Iadecola and Hsieh give the whole-space chiral-index bound of 64 for this ring. [Floquet Supersymmetry, Eqs. (6)–(12) and Appendix A](https://arxiv.org/abs/1710.05927)
