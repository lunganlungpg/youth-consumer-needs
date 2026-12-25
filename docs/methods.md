# Methods

How the numbers were tested, with the assumptions behind each formula. The code is in [`src/youthneeds`](../src/youthneeds). The interactive page uses the same formulas.

1. [How sure is a percentage?](#1-how-sure-is-a-percentage)
2. [How many answers are enough?](#2-how-many-answers-are-enough)
3. [Do two groups differ?](#3-do-two-groups-differ)
4. [Said, known, done](#4-said-known-done)
5. [Limits](#5-limits)

## 1. How sure is a percentage?

Of $`n`$ people who answer, a share $`\hat p`$ says yes. Assume a simple random sample. The **Wilson interval** contains every true share $`p`$ for which this result is not surprising:

```math
(\hat p - p)^2 \le z^2 \, \frac{p(1-p)}{n}, \qquad z = 1.96 \text{ for } 95\%.
```

Solving the quadratic equation gives

```math
\frac{1}{1 + z^2/n} \left( \hat p + \frac{z^2}{2n} \pm z \sqrt{\frac{\hat p (1 - \hat p)}{n} + \frac{z^2}{4n^2}} \right).
```

It stays between 0 and 1 and works for small samples. Real surveys use weights and quotas. Their **design effect** $`d`$ makes them only as precise as a random sample of $`n/d`$ people. Reports seldom give it, so the intervals here use $`d = 1`$ and are a lower limit of the uncertainty.

![Shares with 95% intervals](../figures/margins.svg)

*Only surveys that name their number of answers can be shown. Most of the others in this repository do not.*

## 2. How many answers are enough?

For a margin of error of $`\pm e`$, a simple random sample needs about

```math
n = \frac{z^2 \, p(1-p)}{e^2}
```

answers. The worst case is $`p = 0.5`$: 385 answers for 5 points, 1,068 for 3 points. Halving the margin takes four times as many people.

## 3. Do two groups differ?

Two separate groups gave the shares $`p_1`$ and $`p_2`$, with Wilson intervals $`(l_1, u_1)`$ and $`(l_2, u_2)`$. **Newcombe's interval** for the difference $`p_1 - p_2`$ is

```math
\left( d - \sqrt{(p_1 - l_1)^2 + (u_2 - p_2)^2}, \;\; d + \sqrt{(u_1 - p_1)^2 + (p_2 - l_2)^2} \right), \qquad d = p_1 - p_2.
```

If it contains zero, the data do not show which group is higher. The groups must consist of different people: two answers to the same question from the same people cannot be compared this way.

**Example.** In the protein and fibre survey, 65% of Gen X and 58% of younger people ate too little fibre. The sizes of the groups were not reported. With 625 people in each, the difference of 7 points would have an interval from 1.6 to 12.3 points: probably real, but its size is uncertain.

## 4. Said, known, done

![Say they know, know, and eat](../figures/protein_knowledge.svg)

Let $`S`$ be the people who say they know their protein need and $`K`$ those who can name it. Even if everyone in $`K`$ is also in $`S`$, the share who say so wrongly is at least $`P(S) - P(K) = 74\% - 44\% = 30\%`$. A question about knowledge should therefore ask for the answer, not for the feeling of knowing.

The recommendation of 0.83 g per kg of body weight gives 54 g a day at 65 kg and 46 g at 55 kg. The limit of 41 g in the survey is lower than both.

## 5. Limits

- This is a **desk survey**. It collects what others published. Nobody was interviewed for it.
- Many figures come from companies that sell something related. The source is always named.
- Most reports do not publish their data, so weights, question wording and response rates could not be looked at.
- Results for five large cities do not describe rural India.
- Nothing here is medical or dietary advice.
