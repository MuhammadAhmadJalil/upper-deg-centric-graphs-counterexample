# A counterexample to Conjecture 3.1 on upper deg-centric graphs

This note gives an explicit counterexample to the neighbourhood-size inequality in Conjecture 3.1 of Thalavayalil, Kok and Naduvath (2025). Both graphs are finite, simple, connected and undirected, and have five vertices. The example uses vertices of strictly different degrees.

## 1. Statement and notation

For a graph $G$, let $d_G(v,w)$ be the shortest-path distance and $\deg_G(v)$ the degree of $v$. Define the outgoing upper deg-centric neighbourhood (as in Section 3 of the original paper) by

$$
N^+_G(v)=\{w\in V(G):\deg_G(v)\le d_G(v,w)<\deg_G(w)\}.
$$

Here $N^+_G(v)$ abbreviates the paper's outgoing-neighbourhood notation. Conjecture 3.1, interpreting the inequality between neighbourhoods in the paper as an inequality of their cardinalities, asserts that whenever $|V(G)|=|V(H)|$,

$$
\deg_G(v)\le\deg_H(u)\quad\Longrightarrow\quad |N^+_G(v)|\ge |N^+_H(u)|.
$$

## 2. Counterexample

![Two five-vertex graphs: a path and a complete graph on four vertices with a fifth vertex joined to two of them.](figures/counterexample.svg)

### Graph G: the path P₅

Let $V(G)=\{v,a,b,c,d\}$ and let the edges form the path $v-a-b-c-d$. The selected endpoint $v$ has degree 1.

| Vertex | Distance from v | Degree | In outgoing neighbourhood? |
|---|---:|---:|---|
| a | 1 | 2 | Yes |
| b | 2 | 2 | No |
| c | 3 | 2 | No |
| d | 4 | 1 | No |

Only $a$ satisfies the defining inequality. Consequently, $N^+_G(v)=\{a\}$ and $|N^+_G(v)|=1$.

### Graph H: K₄ with one additional vertex

Take a complete graph on vertices $p,q,r,s$ and add a fifth vertex $u$, joined to $p$ and $q$ only. Thus $\deg_H(u)=2$.

| Vertex | Distance from u | Degree | In outgoing neighbourhood? |
|---|---:|---:|---|
| p | 1 | 4 | No |
| q | 1 | 4 | No |
| r | 2 | 3 | Yes |
| s | 2 | 3 | Yes |

The vertices $r$ and $s$ each satisfy $2\le 2<3$, while $p$ and $q$ fail the lower bound on distance. Hence $N^+_H(u)=\{r,s\}$ and $|N^+_H(u)|=2$.

### Conclusion

The two graphs have equal order, and

$$
\deg_G(v)=1<2=\deg_H(u),
$$

but

$$
|N^+_G(v)|=1<2=|N^+_H(u)|.
$$

This contradicts the conjectured inequality. Therefore Conjecture 3.1, under its natural cardinality interpretation, is false. $\square$

## 3. Reproduce the verification

The included Python script computes shortest-path distances and neighbourhoods directly from the edge lists, and checks the contradiction. It requires Python 3 and no external packages.

```sh
python verify.py
```

See [verification output](verification.txt) for a recorded run. The proof above does not depend on computational verification.

## Reference

T. T. Thalavayalil, J. Kok and S. Naduvath, “A study on upper deg-centric graphs,” *TWMS Journal of Applied and Engineering Mathematics*, **15**(7) (2025), 1824–1835. Section 3, p. 1834, Conjecture 3.1.

- [Original journal article (PDF)](https://jaem.isikun.edu.tr/web/images/articles/vol.15.no.7/17.pdf)
- [Institutional repository record](https://belgelik.isikun.edu.tr/xmlui/handle/iubelgelik/6932)

## Status and acknowledgement

This is an informal mathematical note, not a peer-reviewed publication. AI assistance (ChatGPT) was used to develop and check the counterexample and prepare this repository. No claim of priority or originality is made; previous literature may contain a related example. Feedback and corrections are welcome.
