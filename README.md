# Counterexamples to 50 OEIS conjectures

[![checks](https://github.com/VikramMenon09/oeis-counterexamples/actions/workflows/ci.yml/badge.svg)](https://github.com/VikramMenon09/oeis-counterexamples/actions/workflows/ci.yml)

Disproofs of 50 conjectures recorded in the [On-Line Encyclopedia of Integer Sequences](https://oeis.org). Each has a short paper with a proof and a program that checks it. Four are also proved in Lean 4.

**[Browse them on the website](https://vikrammenon09.github.io/oeis-counterexamples/)**

These are small conjectures, not famous ones. The results were found, and the papers and proofs written, by an AI system. They have not been peer reviewed. **Many of them had already been disproved by others** ([details](#earlier-disproofs)).

## Five to start with

| Conjecture | Why it is false | Lean proof |
|---|---|---|
| **[A181595](https://vikrammenon09.github.io/oeis-counterexamples/c/A181595.html)** (Shevelev, 2010). A near-perfect number's redundant divisor, unless it is a power of 2, belongs to no other near-perfect number. | 136 belongs to both 9112 and 172923592. | Yes |
| **[A057368](https://vikrammenon09.github.io/oeis-counterexamples/c/A057368.html)** (Noe, 2007). The Gaussian primes n + bi with 0 ≤ b ≤ n never outnumber the primes up to n. | At n = 512720 there are 42666 against 42493. | No |
| **[A083020](https://vikrammenon09.github.io/oeis-counterexamples/c/A083020.html)** (Hilliard, 2003). 3^(3^n) + 2 is never divisible by a square greater than 1. | 31² divides it at n = 18. Already disproved by others. | Yes |
| **[A071069](https://vikrammenon09.github.io/oeis-counterexamples/c/A071069.html)** (Cloitre, 2002). If k lies strictly between n³ and (n+1)³, the next cube at or above k² is more than n away. | 367806³ − 223063347² = 207, with n = 606. | Yes |
| **[A051924](https://vikrammenon09.github.io/oeis-counterexamples/c/A051924.html)** (Detlefs, 2013). C(2n, n) − C(2n−2, n−1) leaves remainder n + 2 on division by n² exactly when n is an odd prime. | It also does for the composite n = 16843². Already disproved by others. | Yes |

## Check them yourself

**The programs.** Each one recomputes its counterexample. Most take seconds.

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python papers/A181595/verify.py
```

To run all 50, use `./scripts/check-papers.sh .venv/bin/python`.

**The Lean proofs.** [Challenge.lean](Challenge.lean) holds the definitions and statements to read. [Solution.lean](Solution.lean) holds the proofs, which use core Lean only. With [Lean](https://lean-lang.org) installed, run `lake build`.

## How these were made

Claude (Opus 5.5 and Opus 5.6), an AI system from Anthropic run through Claude Code, chose the conjectures, found the counterexamples, and wrote the papers, programs and Lean proofs. Vikram Menon initiated and directed the project and takes responsibility for its contents.

## What is and isn't claimed

- **Review.** No independent mathematician has checked these papers. The programs and Lean proofs were written by the same AI system that found the results.
- **Priority.** Nothing here is claimed to be the first disproof. Each conjecture was still shown as open in the OEIS data used, but that does not mean it was unsolved. See [Earlier disproofs](#earlier-disproofs).
- **Known ingredients.** The pair in A071069 was already known from work on Hall's conjecture (OEIS A199496). That squares of Wolstenholme primes pass the test behind A051924 follows from McIntosh (1995).
- **Scope.** The A181595 counterexample does not affect the conjecture for odd divisors.

Found a mistake or an earlier disproof? Please [open an issue](https://github.com/VikramMenon09/oeis-counterexamples/issues).

## Earlier disproofs

*Corrected on 22 December 2026. This page used to say that a limited search had found no earlier disproof of the five conjectures above. That was wrong for two of them.*

- **A051924** was already disproved in [open-math-agents](https://github.com/lefttosolve2/open-math-agents/blob/HEAD/proofs/oeis-a051924.lean) (28 November 2026), with the same number, 16843².
- **A083020** was already disproved in [open-math-agents](https://github.com/lefttosolve2/open-math-agents/blob/HEAD/proofs/oeis-a083020.lean) (28 November 2026), at n = 73. Its review notes also mention n = 18.
- **A181595, A057368 and A071069** (the weak conjecture): no earlier disproof was found in that collection. This is not a guarantee.
- **The other 45:** 43 appear to have been disproved by others already, mostly in open-math-agents and [trureturing](https://github.com/the-omega-institute/trureturing), often with the same counterexample. No earlier disproof was found for A341577 or A072923. For A072923, open-math-agents disproves a version that counts distinct primes, which is not the count the OEIS entry uses.

## All 50

| OEIS | Result | Conjectured by | Files |
|---|---|---|---|
| [A001566](https://vikrammenon09.github.io/oeis-counterexamples/c/A001566.html) | The numbers $(L(2^{n+1})-7)/40$ are not all squarefree | Gerald McGarvey, 2004 | [PDF](papers/A001566/paper.pdf) · [code](papers/A001566/verify.py) |
| [A044140](https://vikrammenon09.github.io/oeis-counterexamples/c/A044140.html) | Numbers whose base-7 digits first show the block 02 do not follow the conjectured recurrence | Colin Barker, 2019 | [PDF](papers/A044140/paper.pdf) · [code](papers/A044140/verify.py) |
| [A046385](https://vikrammenon09.github.io/oeis-counterexamples/c/A046385.html) | A counterexample to a finiteness conjecture of Pfoertner on palindromes with palindromic prime factors | Hugo Pfoertner, 2019 | [PDF](papers/A046385/paper.pdf) · [code](papers/A046385/verify.py) |
| [A046960](https://vikrammenon09.github.io/oeis-counterexamples/c/A046960.html) | Records of decrease of the Bessel function $J_0$ at the integers do not follow the conjectured recurrence | Chai Wah Wu, 2021 | [PDF](papers/A046960/paper.pdf) · [code](papers/A046960/verify.py) |
| [A046963](https://vikrammenon09.github.io/oeis-counterexamples/c/A046963.html) | Records of decrease of $\lvert Y_0\rvert $ at the integers do not follow the conjectured recurrence | Chai Wah Wu, 2021 | [PDF](papers/A046963/paper.pdf) · [code](papers/A046963/verify.py) |
| [A051924](https://vikrammenon09.github.io/oeis-counterexamples/c/A051924.html) | The congruence $\binom{2n}{n}-\binom{2n-2}{n-1}\equiv n+2\pmod{n^2}$ holds for the composite $n=16843^2$ | Gary Detlefs, 2013 | [PDF](papers/A051924/paper.pdf) · [code](papers/A051924/verify.py) |
| [A057368](https://vikrammenon09.github.io/oeis-counterexamples/c/A057368.html) | Gaussian primes with a given real part can outnumber the rational primes up to it | T. D. Noe, 2007 | [PDF](papers/A057368/paper.pdf) · [code](papers/A057368/verify.py) |
| [A060212](https://vikrammenon09.github.io/oeis-counterexamples/c/A060212.html) | Primes $q$ with $6q\pm1$ both prime are sparser than conjectured: a counterexample to a conjecture of White | Carl R. White, 2023 | [PDF](papers/A060212/paper.pdf) · [code](papers/A060212/verify.py) |
| [A070961](https://vikrammenon09.github.io/oeis-counterexamples/c/A070961.html) | Most integers differ from a given one in their number of prime factors: a counterexample to a conjecture of Cloitre | Benoit Cloitre, 2002 | [PDF](papers/A070961/paper.pdf) · [code](papers/A070961/verify.py) |
| [A071069](https://vikrammenon09.github.io/oeis-counterexamples/c/A071069.html) | A counterexample to the weak conjecture in OEIS A071069 on cubes just above squares | Benoit Cloitre, 2002 | [PDF](papers/A071069/paper.pdf) · [code](papers/A071069/verify.py) |
| [A071622](https://vikrammenon09.github.io/oeis-counterexamples/c/A071622.html) | On the parity of $\lfloor (4/3)^k\rfloor$: a counterexample to a conjecture of Cloitre | Benoit Cloitre, 2002 | [PDF](papers/A071622/paper.pdf) · [code](papers/A071622/verify.py) |
| [A072872](https://vikrammenon09.github.io/oeis-counterexamples/c/A072872.html) | The least $k$ with $n\mid 2^k-k$ can exceed the $n$th prime | Benoit Cloitre, 2002 | [PDF](papers/A072872/paper.pdf) · [code](papers/A072872/verify.py) |
| [A072923](https://vikrammenon09.github.io/oeis-counterexamples/c/A072923.html) | The proportion of k up to n with floor of (1+1/k) to the n-th power prime tends to 0.461, not 0.47 | Benoit Cloitre, 2002 | [PDF](papers/A072923/paper.pdf) · [code](papers/A072923/verify.py) |
| [A076935](https://vikrammenon09.github.io/oeis-counterexamples/c/A076935.html) | A counterexample to a floor formula of Cloitre for a nested recurrence | Benoit Cloitre, 2002 | [PDF](papers/A076935/paper.pdf) · [code](papers/A076935/verify.py) |
| [A078613](https://vikrammenon09.github.io/oeis-counterexamples/c/A078613.html) | Integers with as many prime factors 4k+1 as 4k+3 have logarithmic density zero | Benoit Cloitre, 2003 | [PDF](papers/A078613/paper.pdf) · [code](papers/A078613/verify.py) |
| [A079063](https://vikrammenon09.github.io/oeis-counterexamples/c/A079063.html) | A disproof of Cloitre's conjecture that the Andrica gap count grows like the square root of the index | Benoit Cloitre, 2003 | [PDF](papers/A079063/paper.pdf) · [code](papers/A079063/verify.py) |
| [A083020](https://vikrammenon09.github.io/oeis-counterexamples/c/A083020.html) | The numbers $3^{3^n}+2$ are not all squarefree | Cino Hilliard, 2003 | [PDF](papers/A083020/paper.pdf) · [code](papers/A083020/verify.py) |
| [A087371](https://vikrammenon09.github.io/oeis-counterexamples/c/A087371.html) | The least $k$ with $10^k+2n-1$ prime is unbounded: a counterexample to a conjecture of Murthy | Amarnath Murthy, 2003 | [PDF](papers/A087371/paper.pdf) · [code](papers/A087371/verify.py) |
| [A087372](https://vikrammenon09.github.io/oeis-counterexamples/c/A087372.html) | The least $k$ with $3^k+2n$ prime is unbounded | Amarnath Murthy, 2003 | [PDF](papers/A087372/paper.pdf) · [code](papers/A087372/verify.py) |
| [A088276](https://vikrammenon09.github.io/oeis-counterexamples/c/A088276.html) | A covering set for $10^k+r$ with $r\equiv0\pmod 3$ | Amarnath Murthy, 2003 | [PDF](papers/A088276/paper.pdf) · [code](papers/A088276/verify.py) |
| [A090892](https://vikrammenon09.github.io/oeis-counterexamples/c/A090892.html) | The solutions of a floor equation with ratio sqrt 2 do not stay within bounded distance of 2n | Benoit Cloitre, 2004 | [PDF](papers/A090892/paper.pdf) · [code](papers/A090892/verify.py) |
| [A090893](https://vikrammenon09.github.io/oeis-counterexamples/c/A090893.html) | The solutions of a floor equation with ratio sqrt 3 do not stay within bounded distance of 3n | Benoit Cloitre, 2004 | [PDF](papers/A090893/paper.pdf) · [code](papers/A090893/verify.py) |
| [A100682](https://vikrammenon09.github.io/oeis-counterexamples/c/A100682.html) | The next exception in a floor formula for fourth roots of pentatope numbers | Charles R Greathouse IV, 2012 | [PDF](papers/A100682/paper.pdf) · [code](papers/A100682/verify.py) |
| [A103225](https://vikrammenon09.github.io/oeis-counterexamples/c/A103225.html) | A counterexample to a conjectured bound of McEachen for a Gaussian totient function | Bill McEachen, 2025 | [PDF](papers/A103225/paper.pdf) · [code](papers/A103225/verify.py) |
| [A114111](https://vikrammenon09.github.io/oeis-counterexamples/c/A114111.html) | Record positions in a divisor-count permutation of the integers do not follow the conjectured recurrence | Chai Wah Wu, 2022 | [PDF](papers/A114111/paper.pdf) · [code](papers/A114111/verify.py) |
| [A114782](https://vikrammenon09.github.io/oeis-counterexamples/c/A114782.html) | Primes $p\equiv1\pmod 3$ for which $10^k+p$ is never prime | Amarnath Murthy, 2005 | [PDF](papers/A114782/paper.pdf) · [code](papers/A114782/verify.py) |
| [A120427](https://vikrammenon09.github.io/oeis-counterexamples/c/A120427.html) | Even legs of primitive Pythagorean triangles grow sublinearly: a counterexample to a conjecture of Selle | Lothar Selle, 2022 | [PDF](papers/A120427/paper.pdf) · [code](papers/A120427/verify.py) |
| [A160268](https://vikrammenon09.github.io/oeis-counterexamples/c/A160268.html) | Squares do not preserve a Collatz-type inequality for cyclotomic cosets | Vladimir Shevelev, 2009 | [PDF](papers/A160268/paper.pdf) · [code](papers/A160268/verify.py) |
| [A175625](https://vikrammenon09.github.io/oeis-counterexamples/c/A175625.html) | A Wieferich counterexample to a conjecture of McEachen on a base-2 primality test | Bill McEachen, 2023 | [PDF](papers/A175625/paper.pdf) · [code](papers/A175625/verify.py) |
| [A178375](https://vikrammenon09.github.io/oeis-counterexamples/c/A178375.html) | A counterexample to a conjecture on common prime divisors of Lucas and Perrin numbers | Vladimir Shevelev, 2010 | [PDF](papers/A178375/paper.pdf) · [code](papers/A178375/verify.py) |
| [A181595](https://vikrammenon09.github.io/oeis-counterexamples/c/A181595.html) | A counterexample to a conjecture of Shevelev on suitable divisors of near-perfect numbers | Vladimir Shevelev, 2010 | [PDF](papers/A181595/paper.pdf) · [code](papers/A181595/verify.py) |
| [A196226](https://vikrammenon09.github.io/oeis-counterexamples/c/A196226.html) | Three congruences for $\sigma_k(m)$ on A196226 fail at $m=690$ | John W. Layman, 2011 | [PDF](papers/A196226/paper.pdf) · [code](papers/A196226/verify.py) |
| [A214074](https://vikrammenon09.github.io/oeis-counterexamples/c/A214074.html) | The least $m$ with $\gcd(2^n-m,3^n-m)=1$ equals $3$ at $n=1186095$, outside the conjectured class $n\equiv121\pmod{330}$ | Clark Kimberling, 2012 | [PDF](papers/A214074/paper.pdf) · [code](papers/A214074/verify.py) |
| [A223911](https://vikrammenon09.github.io/oeis-counterexamples/c/A223911.html) | Tiered orders have two asymptotic constants, one for each parity | Vaclav Kotesovec, 2015 | [PDF](papers/A223911/paper.pdf) · [code](papers/A223911/verify.py) |
| [A231548](https://vikrammenon09.github.io/oeis-counterexamples/c/A231548.html) | The sum of non-divisors can decrease over a step of three | Jaroslav Krizek, 2013 | [PDF](papers/A231548/paper.pdf) · [code](papers/A231548/verify.py) |
| [A252782](https://vikrammenon09.github.io/oeis-counterexamples/c/A252782.html) | Euler transforms of $n$-th powers grow like $3^{n^2/3}$: a conjectured constant corrected | Vaclav Kotesovec, 2016 | [PDF](papers/A252782/paper.pdf) · [code](papers/A252782/verify.py) |
| [A285429](https://vikrammenon09.github.io/oeis-counterexamples/c/A285429.html) | The frequency of 1 in the fixed point of 0 to 11, 1 to 100: a correction to a conjecture of Kimberling | Clark Kimberling, 2017 | [PDF](papers/A285429/paper.pdf) · [code](papers/A285429/verify.py) |
| [A289004](https://vikrammenon09.github.io/oeis-counterexamples/c/A289004.html) | Iterates of a two-block substitution have no linear recurrence: a counterexample to a conjecture of Kimberling | Clark Kimberling, 2017 | [PDF](papers/A289004/paper.pdf) · [code](papers/A289004/verify.py) |
| [A289129](https://vikrammenon09.github.io/oeis-counterexamples/c/A289129.html) | A fixed word without letter frequencies: a counterexample to a conjecture of Kimberling | Clark Kimberling, 2017 | [PDF](papers/A289129/paper.pdf) · [code](papers/A289129/verify.py) |
| [A301517](https://vikrammenon09.github.io/oeis-counterexamples/c/A301517.html) | A composite square ratio of divisor sums: a counterexample to a conjecture of Lagneau | Michel Lagneau, 2018 | [PDF](papers/A301517/paper.pdf) · [code](papers/A301517/verify.py) |
| [A307616](https://vikrammenon09.github.io/oeis-counterexamples/c/A307616.html) | The least multiplier leaving only prime powers does not follow the conjectured recurrence | Charlie Neder, 2019 | [PDF](papers/A307616/paper.pdf) · [code](papers/A307616/verify.py) |
| [A319927](https://vikrammenon09.github.io/oeis-counterexamples/c/A319927.html) | Odd non-unitary divisor sums need not divide non-unitary divisor sums: a counterexample to a conjecture of Ianakiev | Ivan N. Ianakiev, 2018 | [PDF](papers/A319927/paper.pdf) · [code](papers/A319927/verify.py) |
| [A328987](https://vikrammenon09.github.io/oeis-counterexamples/c/A328987.html) | A greedy complementary triple of sequences does not satisfy the conjectured recurrence | Colin Barker; Stefano Spezia, 2019 | [PDF](papers/A328987/paper.pdf) · [code](papers/A328987/verify.py) |
| [A332102](https://vikrammenon09.github.io/oeis-counterexamples/c/A332102.html) | A rounding formula for $2m^n\le\sum_{k<m}k^n$ fails at a 1614-digit exponent | M. F. Hasler, 2020 | [PDF](papers/A332102/paper.pdf) · [code](papers/A332102/verify.py) |
| [A341577](https://vikrammenon09.github.io/oeis-counterexamples/c/A341577.html) | A better near-integer product of logarithms: a counterexample to a conjecture of Paulovic | Michal Paulovic, 2021 | [PDF](papers/A341577/paper.pdf) · [code](papers/A341577/verify.py) |
| [A355255](https://vikrammenon09.github.io/oeis-counterexamples/c/A355255.html) | A counterexample to a power-of-two conjecture of Kagey on differences of binary necklaces | Peter Kagey, 2022 | [PDF](papers/A355255/paper.pdf) · [code](papers/A355255/verify.py) |
| [A363796](https://vikrammenon09.github.io/oeis-counterexamples/c/A363796.html) | An algebraic obstruction in A363796: $p^{320000}+640000$ is never prime | Robert Israel, 2023 | [PDF](papers/A363796/paper.pdf) · [code](papers/A363796/verify.py) |
| [A376359](https://vikrammenon09.github.io/oeis-counterexamples/c/A376359.html) | Positions of numbers ending in 2 in the square base can be 11 apart | Clark Kimberling, 2024 | [PDF](papers/A376359/paper.pdf) · [code](papers/A376359/verify.py) |
| [A376360](https://vikrammenon09.github.io/oeis-counterexamples/c/A376360.html) | A gap of twelve in the positions of greedy square representations ending in 3 | Clark Kimberling, 2024 | [PDF](papers/A376360/paper.pdf) · [code](papers/A376360/verify.py) |
| [A398141](https://vikrammenon09.github.io/oeis-counterexamples/c/A398141.html) | Record lows of $(\sin k)^k$ are not always convergents, semiconvergents or $p+2r$: a counterexample to a conjecture of Bhatt | Jwalin Bhatt, 2026 | [PDF](papers/A398141/paper.pdf) · [code](papers/A398141/verify.py) |

## Citing and reuse

Use GitHub's "Cite this repository" button, or [CITATION.cff](CITATION.cff).

- Code and Lean proofs: [Apache 2.0](LICENSE).
- Papers and website text: [CC BY 4.0](LICENSE-papers.md).
- Conjectures and sequence data quoted from the OEIS: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
