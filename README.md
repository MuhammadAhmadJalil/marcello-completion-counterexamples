# Counterexamples to Marcello's Completion Conjecture

A mathematical note refuting Conjecture 1(a) in Johan Kok's *Marcello's completion of graphs* (2025), establishing minimum counterexample order seven, and giving an exact criterion for one-round completion.

## Source

J. Kok, *Marcello's completion of graphs*, Open Journal of Discrete Applied Mathematics **8**(3), 48–58 (2025), published 24 December 2025. [DOI: 10.30538/psrp-odam2025.0122](https://doi.org/10.30538/psrp-odam2025.0122). See Definition 1 and Conjecture 1(a), Section 5. The preprint is [arXiv:2507.02015](https://arxiv.org/abs/2507.02015).

## Main result

Conjecture 1(a) asserts that a connected, noncomplete graph with at most one pendant vertex has Marcello number one whenever the initial edge count plus the total eligible degree capacity exceeds the number of edges in a complete graph of the same order.

Let $G=K_{2,5}-e$, where $e$ is any edge. Then $G$ has seven vertices, nine edges and degree sequence $(5,4,2,2,2,2,1)$. It satisfies the strict inequality $9+18=27>21$. However, its independent set of five vertices needs ten internal edges and can initiate at most nine in the first round. At least one edge remains missing, regardless of the order or choices of local iterations. Thus the conjecture is false.

## Results at a glance

| Graph | Order | Existing edges | Edge count + capacity | Complete graph edges | Missing edges in witness set | Witness capacity |
|---|---:|---:|---:|---:|---:|---:|
| $K_{2,5}-e$ | 7 | 9 | 27 | 21 | 10 | 9 |
| $K_{2,6}$ | 8 | 12 | 36 | 28 | 15 | 12 |
| Triangle with two new vertices on each side | 9 | 15 | 45 | 36 | 15 | 12 |

For an eligible vertex $v$, let $b(v)=\deg_G(v)$, and set $b(v)=0$ for ineligible vertices. For a noncomplete graph in the domain of Definition 1, one-round completion is possible **if and only if**, for every vertex subset $S$,

$$
\binom{|S|}{2}-|E(G[S])|\leq \sum_{v\in S}b(v).
$$

The proof uses Hall's marriage theorem to assign each missing edge to an endpoint with sufficient capacity. It also gives a short proof that no graph of order at most six satisfies the conjecture's hypotheses and violates its conclusion.

## Files and reproduction

- [PROOF.md](PROOF.md) — complete proofs, explicit graph constructions, and source context.
- [verify.py](verify.py) — verifies the three examples and exhaustively checks all labelled simple graphs of orders 3–6 against the exact criterion.
- [verification.txt](verification.txt) — output from a successful run.
- [references.bib](references.bib) — bibliographic reference.

Requires Python 3.10 or later; no third-party dependencies.

```sh
python verify.py
```

## Scope and priority

This note concerns only Conjecture 1(a); it does not claim to resolve part (b). In particular, Kok's Proposition 1 and its proof already explicitly rule out one-round completion of $K_{2,6}$. Its use here identifies an inconsistency between that result and the conjecture. A targeted literature search on 7 December 2026 did not identify an independent earlier disproof, but publication priority has not been established. This is a research note, not a peer-reviewed publication.
