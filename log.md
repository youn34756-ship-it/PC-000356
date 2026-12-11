# PC-356 work log

## Scope and prior work

The December 6, 2026 official package defines the fixed 12-site drive and accepts rational symmetry projectors in one JSON file. The package gives 64 guaranteed pairs as the published baseline. The official issue search for `PC-356` returned no matching submission on December 11, 2026. A literature search identified the chiral-index argument and its published 64-pair application. [Registered task package](https://huggingface.co/datasets/OpenPhysics-Bench/physics-commons-tasks/tree/main/tasks/PC-000356) · [Iadecola and Hsieh](https://arxiv.org/abs/1710.05927)

## Construction and validation

1. Split translation eigenspaces by the order of the eigenvalue, then split each block by reflection sign. Sum signed traces by enumerating configurations fixed by the dihedral actions. Replace the exploratory trigonometric calculation of the projector coefficients by their integer Ramanujan formula.
2. Generate the rational projectors in `submission/pairing.json`. In the first local attempt the Linux checker tried to use `os.O_NONBLOCK`, which the Windows interpreter lacks. Rerun the untouched checker in WSL Ubuntu 22.04. CPython 3.10.12 accepted the certificate under a 30-second local cap. The final rerun took 0.21 seconds including process overhead.
3. Search small integer orbit coefficients. The first tested coefficient vector gives modular ranks 998 and 940. Recompute with exact arithmetic in each translation sector and check again in the uncompressed 1088-by-1024 and 960-by-1024 blocks. The direct computation agrees with both ranks.
4. Use the linear term of the Schur complement of the other kick eigenspace to pass from those ranks to upper bounds on the actual pinned eigenspaces for small nonzero pulse strength. The upper bounds agree with the uniform index lower bounds.
5. Recompute the signed traces and sector sums independently in Lean 4.35.0. The Lean kernel checks the numerical lower-bound calculation in 52.60 seconds with only `propext`. The paper proof and exact modular replay establish saturation.

The [trajectory excerpt](trace/codex-pc356.jsonl) records task-scoped tool calls and results. It omits personal paths and unrelated conversation.
