# Direct products of two finite simple groups of prescribed order

**Raditya Muhyidin Wijaya**  
Independent Researcher  
[ORCID 0009-0000-7625-6596](https://orcid.org/0009-0000-7625-6596)  
30 December 2026

[Read the paper](paper/manuscript.pdf) | [LaTeX source](paper/manuscript.tex) | [Verification record](code/verification_log.txt) | [Checksums](SHA256SUMS)

Preprint & Verification Release (`v1.0`). No claim of peer review or publication priority is made.

## How many groups can share one order?

Daniel Sebald asks in [MathOverflow 386233](https://mathoverflow.net/questions/386233/orders-of-finite-2-simple-groups) whether arbitrarily many pairwise nonisomorphic direct products of two finite simple groups can have the same order. The answer is **no**. The prescribed integer $N$ is the order of the whole product. The simple factors may have different orders, may repeat and may be cyclic of prime order.

**Theorem 1.1** gives an absolute bound $C$ on the number of such groups of order $N$ for every $N\ge1$. The result is unconditional and uses the classification of finite simple groups (CFSG). Equation (6.8) on page 17 assembles the bound, with the numerical choices in (4.1), the field count in (5.7), Corollary 5.4 and the partner counts in Section 6. The constant is large. [Stefan Kohl's four examples](https://mathoverflow.net/a/440539) at $3\,657\,830\,400$ give a lower bound. We make no claim that four is sharp.

**Theorem 1.2** gives a separate, completely CFSG-free bound of **269** for unordered pairs of **numerical orders** drawn from primes, $n!/2$ for $n\ge5$ and $|\mathrm{PSL}_2(q)|=q(q^2-1)/\gcd(2,q-1)$ for prime powers $q\ge4$. The bound applies only to this restricted set. A value represented in several ways enters the set once.

## Reading guide

- Sections 2 and 3 bound the factorial pairs by 180 and obtain $180+10+2+75+1+1=269$. The allowance of ten covers both pairs of projective-line orders and a prime times a projective-line order at least $\sqrt N$.
- Section 4 gives the order formulas and explains the sign in the minus-type orthogonal divisor $\gcd(4,q^r+1)$. Section 5 bounds the number of fields that occur among Lie type orders $A$ with $A\mid M$ and $A\ge M^\delta$.
- Section 6 treats small partners. Two nearby primitive indices force a quadratic lower bound when the characteristic is shared. In different characteristics a smaller common multiple controls the possible fields.
- Section 7 treats central quotients, the eventual bound of three factorial pairs and the finite computations. The [literature comparison](STAGE_B_LITERATURE_BASELINE.md) records the scope of earlier work and the source checks.

## Reproduce the finite checks

Use Python 3.9 or later with assertions enabled. Each program runs independently using only the standard library. Run from the package root without optimization flags or a `PYTHONOPTIMIZE` setting. No external data or network access is needed.

~~~text
python -B code/orders.py
python -B code/constants.py
python -B code/menu.py
python -B code/profiles.py
python -B code/edges.py
~~~

| Program | Coverage |
| --- | --- |
| [Order formulas](code/orders.py) | Ten exceptional degrees, 2,220 adjacent classical ranks, 462 orthogonal center checks, 15,000 cyclotomic covers and totient identities, 320,400 index inequalities and factorial pairs through 160. |
| [Rational constants](code/constants.py) | Integer and rational comparisons for the bound 269, the determinant estimate and the absolute constants. Logarithms use a dyadically rescaled series with a bounded tail. |
| [Restricted orders](code/menu.py) | Every repeated product in the restricted set through $10^{16}$, including alternatives with a prime partner. The output lists all 57 collisions. |
| [Polynomial profiles](code/profiles.py) | Products of 402 formulas at field exponents 1 through 6, classical parameters through 14, and seven exceptional types. Tests central divisors at nine primes. |
| [Independent checks](code/edges.py) | A separate implementation covering 38,850 triple lcm comparisons, 800 primitive parts, 250 common-prime support tests, factorial pairs through 500 and 1,499,046 pairs from 1,731 sampled orders. |

The [complete output](code/verification_log.txt) records five zero exit codes. Separate runs with each program alone in a fresh directory gave the same output. The restricted search found 56 double representations and one triple, at $1\,197\,504\,000$. The mixed grid checks the examples at $3\,657\,830\,400$, $5\,283\,532\,800$ and $307\,982\,787\,840\,000\,000$. The grid covers a finite sample. All Python checks are corroborative. Both proofs are mathematical arguments and there is no Lean 4 formalization.

## Reproduce the 19-page PDF

The [compressed tar](arxiv/two-simple-group-orders-arxiv.tar.gz) and [ZIP](arxiv/two-simple-group-orders-arxiv.zip) each contain only `manuscript.tex` at the archive root. The source is 7-bit ASCII and includes the bibliography. Extract either archive in a fresh directory and run the following with Tectonic 0.17.0 and the same TeX resources.

~~~powershell
$env:SOURCE_DATE_EPOCH = '1798588800'
tectonic --keep-logs -Z deterministic-mode manuscript.tex
~~~

Both extracted sources rebuilt the [reference PDF](paper/manuscript.pdf) byte for byte. Different engine versions, fonts or TeX resources may change the bytes. The [final log](paper/manuscript.log) has no undefined citations or references and no overfull boxes. All 14 bibliography entries are cited.

To verify every packaged file except the manifest itself, run the following from the package root with GNU coreutils.

~~~text
sha256sum -c SHA256SUMS
~~~

## Disclosure of AI assistance

OpenAI Codex and Google Antigravity assisted with mathematical development, computational checks and manuscript preparation. The human author, Raditya Muhyidin Wijaya, takes full responsibility for the mathematics, code, references and conclusions.
