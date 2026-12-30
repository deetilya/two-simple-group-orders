# Literature comparison for products of two simple groups

**Private research record, 30 December 2026**  
Raditya Muhyidin Wijaya, Independent Researcher  
[ORCID 0009-0000-7625-6596](https://orcid.org/0009-0000-7625-6596)

## Claim and comparison standard

For a fixed positive integer $N$, count unordered multisets of two finite simple isomorphism classes with $|S||T|=N$. By Jordan-H&ouml;lder these are exactly the isomorphism classes of the corresponding direct products. Both abelian and nonabelian simple groups are allowed. Theorem 1.1 in the [manuscript](paper/manuscript.pdf) gives a single constant valid for every $N$, using CFSG. Theorem 1.2 counts numerical pairs from a smaller arithmetic set and gives 269 without CFSG.

In the sources checked, no earlier result supplied the full uniform estimate by direct substitution. This conclusion is limited to the records and texts located. It cannot establish priority or rule out unpublished work. No independent claim of novelty is attached to each auxiliary estimate.

## Closest results

| Source and location | What it establishes | Difference from the present problem |
| --- | --- | --- |
| [Daniel Sebald, question 386233](https://mathoverflow.net/questions/386233/orders-of-finite-2-simple-groups), 12 March 2021, question and comments | Asks about arbitrarily many finite 2-simple groups sharing a total order. The comments clarify boundedness and give examples. | The two factor orders can change between products. There is no requirement that the factors have equal order. |
| [Stefan Kohl, answer 440539](https://mathoverflow.net/questions/386233/orders-of-finite-2-simple-groups/440539#440539), 9 February 2023 | Four groups of order 3,657,830,400. Three distinct order pairs occur, with two possible simple classes at 20,160. | This gives a lower bound of four. It leaves the upper bound and sharpness undecided. |
| E. Artin, [The orders of the linear groups](https://doi.org/10.1002/cpa.3160080302), 355-365, and [The orders of the classical simple groups](https://doi.org/10.1002/cpa.3160080403), 455-472, Comm. Pure Appl. Math. 8 (1955) | Foundational order comparisons for individual groups. See also the historical introductions of Garge and Glasby, Niemeyer and Popiel. | A bound on the number of classes of one order does not bound the number of factorizations of $N$. The modern simple-group list contains additional families. |
| W. Kimmerle, R. Lyons, R. Sandling and D. N. Teague, [Composition factors from the group ring and Artin's theorem on orders of simple groups](https://doi.org/10.1112/plms/s3-60.1.89), Proc. London Math. Soc. (3) 60 (1990), 89-122, abstract | Describes the Cameron-Teague extension to characteristically simple groups, hence direct powers of a single simple group. | This controls pure powers. The factors considered here may be unrelated. |
| S. M. Garge, [On the orders of finite semisimple groups](https://doi.org/10.1007/BF02829803), Proc. Indian Acad. Sci. Math. Sci. 115 (2005), no. 4, 411-427. [Preprint, Theorem 4.2, p. 10](https://arxiv.org/pdf/math/0409452#page=10) | After common factors are excluded and types B and C identified, classifies coincidences for two split simply connected semisimple algebraic groups with two simple factors each over one common finite field. | Different fields, twisted forms, central quotients and other families require additional arguments. In particular the identities (3) and (8) behave differently on passage to simple quotients. |
| L. Pyber, [Enumerating finite groups of given order](https://doi.org/10.2307/2946623), Ann. of Math. (2) 137 (1993), 203-220, [Lemma 2.3](https://www.researchgate.net/publication/246076337_Enumerating_Finite_Groups_of_Given_Order) | At most $n^3$ groups of order at most $n$ are direct products of nonabelian simple groups. | The number of factors is unrestricted, the count is cumulative and the bound depends on $n$. |

The published title of Garge's paper has **orders** in the plural. The [preprint record](https://arxiv.org/abs/math/0409452) uses **order** in the singular, submitted 23 September 2004 and revised 13 January 2006. The publisher gives November 2005. The theorem numbering used here refers to the revised preprint. Its introduction records the two equal-order phenomena for single simple classes. Corollary 5.4 supplies a sufficient bound independently of that sharper result.

## Classification and order data

- R. A. Wilson, [The Finite Simple Groups](https://doi.org/10.1007/978-1-84800-988-2), Graduate Texts in Mathematics 251, Springer, London, 2009. Chapters 2-5 cover the alternating, classical, exceptional and sporadic groups. The counting argument allows duplicate labels. The 26 sporadic groups and the derived subgroup of the smallest large Ree group account for 27 isolated labels.
- H. P. Tong-Viet, [Simple exceptional groups of Lie type are determined by their character degrees](https://doi.org/10.1007/s00605-011-0301-9), Monatsh. Math. 166 (2012), nos. 3-4, 559-577. [Table 1 of the preprint, p. 3](https://arxiv.org/pdf/1102.4427#page=3) gives all ten exceptional rows. The Suzuki and Ree rows use $q^2$ for the actual field size there. Table 3 of the manuscript uses $q$ for that size. The $F_4$ exponents are $2,6,8,12$. For triality use $(q^{12}-1)/(q^4-1)=q^8+q^4+1$.
- S. P. Glasby, A. C. Niemeyer and T. Popiel, [On the second-largest Sylow subgroup of a finite simple group of Lie type](https://doi.org/10.1017/S0004972718000928), Bull. Aust. Math. Soc. 99 (2019), no. 2, 203-211. [Table 2 of the preprint, p. 4](https://arxiv.org/pdf/1712.05899#page=4) gives classical cyclotomic data. The paper studies nondefining Sylow subgroups of individual groups. Section 4 of the manuscript proves the particular estimates used here with explicit constants.

### Minus-type correction

The [v1 preprint](https://arxiv.org/abs/1712.05899v1) prints $(4,q^r-1)$ for the diagonal divisor in both orthogonal rows. The minus-type divisor is $\gcd(4,q^r+1)$. The sign was checked in the preprint table. No assertion is made about the typeset journal table.

For odd $q$ the special orthogonal group contributes an index two on passing to the kernel of the spinor norm. A further factor two occurs if the negative identity lies in that kernel. In minus type the determinant square class of the form is $(-1)^r$ times a nonsquare. The negative identity is a product of the coordinate reflections, so the spinor norm is this same square class. It is trivial exactly for $q^r\equiv-1\pmod4$. Thus the divisor is four in that case and two otherwise. In even characteristic it is one. See Wilson, Chapter 3, and the [author's notes, Section 3.4](https://webspace.maths.qmul.ac.uk/r.a.wilson/FSG/notes3.pdf#page=13). The independent parity test in [orders.py](code/orders.py) includes rank four at $q=3$, where the two divisors are different.

## Arithmetic inputs

| Reference | Precise use |
| --- | --- |
| A. S. Bang, [Taltheoretiske Unders&oslash;gelser](https://www.jstor.org/stable/24539988) and [continuation](https://www.jstor.org/stable/24540006), Tidsskrift for Mathematik (5) 4 (1886), 70-80, 130-137. See the [volume contents](https://www.jstor.org/stable/i24539913). K. Zsigmondy, [Zur Theorie der Potenzreste](https://doi.org/10.1007/BF01692444), Monatsh. Math. Phys. 3 (1892), 265-284. | For prime $p$ and $m>6$ there is an odd prime of multiplicative order $m$ for $p$ modulo that prime. The [modern statement on p. 3](https://pages.uoregon.edu/kantor/PAPERS/bkpsfinal.pdf#page=3) lists the small exceptions. Both indices in Lemma 6.1 exceed six. |
| J. B. Rosser and L. Schoenfeld, [Approximate formulas for some functions of prime numbers](https://doi.org/10.1215/ijm/1255631807), Illinois J. Math. 6 (1962), 64-94, [Corollary 1, equation (3.6), p. 69](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf#page=6) | The coefficient in the upper bound for $\pi(x)$ is 1.25506 for $x>1$. Lemma 2.3 uses the weaker coefficient 1.3. |
| [NIST Digital Library of Mathematical Functions, equation 5.15.1](https://dlmf.nist.gov/5.15#E1) | The trigamma series gives the derivative estimates for $\log\Gamma(x+1)$ by comparison with integrals. Convexity and the recurrence control the first derivative. |

## Search limits and mathematical contribution

The comparison used the question number, the title, and variants including *orders of finite 2-simple groups*, *products of two finite simple groups*, *order coincidences of semisimple groups*, *characteristically simple groups* and *products of two factorials*. The related [question on equal products of consecutive integers](https://mathoverflow.net/questions/355829/equal-products-of-consecutive-integers) concerns individual identities. Here an equal-interval identity is used to bound how many pairs can represent a single factorial product.

Bibliographic records and title pages were checked separately from the mathematical claims. The scope of the historical Artin papers was cross-checked against later introductions. For the 1990 paper the comparison uses the published abstract. The exceptional and classical tables, Garge's Theorem 4.2, Pyber's Lemma 2.3 and the prime-count and trigamma formulas were checked in the linked texts. The primitive-prime statement was checked in the modern formulation above. This record does not claim a line-by-line review of every historical proof.

The main distinctions are the uniform field count in Proposition 5.1, the treatment of partners that can be arbitrarily small relative to $N$, and the factorial multiplicity estimate in Proposition 2.1. The numerical collision with linear groups in (1.1) illustrates why unique recovery of the field would fail. The restricted bound of 269 is independent of the classification argument. All finite calculations are corroborative and documented in the [verification record](code/verification_log.txt).
