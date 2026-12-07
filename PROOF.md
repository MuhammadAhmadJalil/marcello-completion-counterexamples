# Counterexamples and an exact criterion for one-round Marcello completion

## 1. Setting

All graphs are finite, simple and undirected. We use the published Definition 1 of Kok [1], for a noncomplete graph $G=(V,E)$ of order $n\geq3$ with at least one edge. Put

$$
b(v)=\begin{cases}\deg_G(v),&0<\deg_G(v)<n-1,\\0,&\text{otherwise}.\end{cases}
$$

Each eligible vertex receives at most one turn in the global iteration. In its turn it may initiate at most $b(v)$ edges to current non-neighbours. The capacity is fixed by the graph at the beginning of the iteration, not by its changing degrees. The Marcello number $\varpi(G)$ is the minimum number of global iterations needed to obtain $K_n$.

Conjecture 1(a) in Section 5 claims that if $G$ is connected, noncomplete, has at most one pendant vertex (degree one), and

$$
|E|+\sum_{v\in V}b(v)>\binom n2,
$$

then $\varpi(G)=1$.

## 2. The subset obstruction

For $S\subseteq V$, define $q(S)=\binom{|S|}{2}-|E(G[S])|$, the number of missing edges internal to $S$.

**Lemma.** If $q(S)>\sum_{v\in S}b(v)$ for some $S$, then one global iteration cannot complete $G$.

**Proof.** Every missing edge inside $S$ can be initiated only by one of its endpoints, both of which belong to $S$. Each such vertex can initiate at most its fixed capacity. Hence at most $\sum_{v\in S}b(v)$ internal missing edges can be added. A strict deficit leaves at least one absent edge. This applies to every permissible iteration, irrespective of its order or edge choices. $\square$

## 3. Three counterexamples

### 3.1. Seven vertices: $K_{2,5}-e$

Let $A=\{a,b\}$ and $B=\{x_1,x_2,x_3,x_4,x_5\}$. Include all cross edges except $bx_1$, and no internal edges in either part. Every vertex is connected to $a$ directly or via another vertex of $B$. The graph is noncomplete, with exactly one pendant vertex $x_1$. Its degrees are $(5,4,1,2,2,2,2)$, all eligible, and $|E|=9$. Therefore

$$
9+(5+4+1+4\cdot2)=27>21=\binom72.
$$

But $B$ is independent, so $q(B)=10$, whereas its total capacity is $1+4\cdot2=9$. By the lemma $\varpi(G)\ne1$. All conjecture hypotheses hold.

### 3.2. Eight vertices: $K_{2,6}$

Include all cross edges between parts of sizes two and six, and no internal edges. The graph is connected and noncomplete, has twelve edges, and degrees $(6,6,2,2,2,2,2,2)$, all eligible. There are no pendant vertices. Its inequality is

$$12+24=36>28=\binom82.$$

The six-vertex independent part has $q(B)=15$ and total capacity $12$. At least three internal edges remain missing after any first global iteration.

### 3.3. Nine vertices: triangle construction

Start with a triangle on $a,b,c$. For each of its three sides, introduce two distinct new vertices adjacent to both endpoints of that side only. The six new vertices form an independent set $B$. The graph is connected and noncomplete, with fifteen edges, degrees $(6,6,6,2,2,2,2,2,2)$ and no pendant vertices. Every vertex is eligible, and

$$15+30=45>36=\binom92.$$

The six new vertices again require fifteen internal edges but have only twelve units of capacity. One-round completion is impossible.

## 4. Exact criterion

**Theorem.** For any noncomplete graph in the domain of Definition 1,

$$
\varpi(G)=1\quad\Longleftrightarrow\quad
q(S)\leq\sum_{v\in S}b(v)\quad\text{for all }S\subseteq V.
$$

**Proof.** Necessity is the contrapositive of the lemma. To prove sufficiency, create a bipartite graph whose left vertices are the missing edges of $G$ and whose right vertices are $b(v)$ distinct capacity slots for each vertex $v$. A missing edge is adjacent to all slots belonging to either of its endpoints.

For any collection $F$ of missing edges, let $S$ consist of their endpoints. Then the number of available neighbouring slots is $\sum_{v\in S}b(v)\geq q(S)\geq |F|$. By Hall's marriage theorem, a matching covers all missing edges. It assigns each missing edge to one endpoint, with no vertex assigned more edges than its capacity.

Now process eligible vertices in any order. At each turn, first initiate every still-missing edge assigned to the current vertex. This is within its initial capacity. If a maximal local addition is required, fill any remaining capacity with other currently missing incident edges until capacity or non-neighbours are exhausted. Extra additions never invalidate the assignment: an edge added earlier simply need not be added again. After all turns every assigned edge is present. If the procedure terminates early because all remaining eligible vertices are already universal, every edge assigned to such a vertex is already present as well; all other assignments have been processed. Thus early termination also yields completeness. Since $G$ was not complete initially, its Marcello number is one. $\square$

This is the capacitated form of Hall's theorem applied to the complement of $G$. Kok's aggregate capacity inequality is the special case $S=V$; it cannot detect deficits restricted to proper subsets.

## 5. Minimum counterexample order

**Theorem.** The smallest possible counterexample to Conjecture 1(a) has order seven.

**Proof.** Section 3.1 supplies a seven-vertex example. Suppose a graph $G$ of order $3\leq n\leq6$ satisfies the conjecture's hypotheses. Let $T$ be its set of non-universal vertices. Connectivity ensures that every vertex in $T$ is eligible, and at most one has degree one. Missing edges never have universal endpoints. For any $S\subseteq V$, removing its universal vertices preserves both $q(S)$ and the sum of capacities. We may therefore check only subsets $S\subseteq T$.

Write $s=|S|$. For $s=0$, the inequality is immediate. For $1\leq s\leq4$,

$$q(S)\leq\binom{s}{2}\leq 2s-1\leq\sum_{v\in S}b(v),$$

because all degrees in $S$ except possibly one are at least two.

If $s=5$ and $S=V$, the conjecture's aggregate inequality gives the required subset inequality. Otherwise $n=6$. The total capacity in $S$ is at least nine. If $S$ contains an edge then $q(S)\leq9$ and there is no deficit. If $S$ contains no edges, each of its five vertices has degree at most one (there is only one vertex outside $S$). Connectivity forces all five degrees to equal one, contradicting the hypothesis of at most one pendant vertex. Thus no five-vertex subset violates the criterion.

Finally, $s=6$ implies $S=V$, and the aggregate inequality applies directly. All subset inequalities hold, so Section 4 gives $\varpi(G)=1$. Hence no counterexample has fewer than seven vertices. $\square$

## 6. Publication context

Proposition 1 of [1] characterizes one-round completion for noncomplete complete bipartite graphs $K_{m,r}$ with $1\leq m\leq r$: it holds when $r\leq2m+1$. The proof explicitly notes the failure for $K_{2,6}$. Section 3.2 therefore exposes an internal contradiction in the original paper rather than claiming a previously unknown Marcello-number fact about that graph.

The note gives a smaller counterexample, a separate nine-vertex construction, a subset criterion, and a proof of minimum order. No priority claim is made for these results. The criterion is a direct application of a classical matching theorem, not a claim of a new general matching theorem. Part (b) is outside the scope of this note. The results have not undergone independent peer review.

## References

[1] J. Kok, *Marcello's completion of graphs*, Open Journal of Discrete Applied Mathematics **8**(3), 48–58 (2025). Published 24 December 2025. [DOI](https://doi.org/10.30538/psrp-odam2025.0122). [Publisher full text](https://pisrt.org/psr-press/journals/odam/04-vol-8-2025-issue-3/marcellos-completion-of-graphs/). Definition 1, Proposition 1, Conjecture 1(a). [Preprint](https://arxiv.org/abs/2507.02015), where the conjecture is numbered 5.1(a).

[2] P. Hall, *On representatives of subsets*, Journal of the London Mathematical Society **s1-10**(1), 26–30 (1935). [DOI](https://doi.org/10.1112/jlms/s1-10.37.26).
