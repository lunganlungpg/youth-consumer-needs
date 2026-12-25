# Youth consumer needs 2026–2027

[![tests](https://github.com/lunganlungpg/youth-consumer-needs/actions/workflows/tests.yml/badge.svg)](https://github.com/lunganlungpg/youth-consumer-needs/actions/workflows/tests.yml)

What Gen Z and Millennials want from brands and shops in 2026–2027: value, proof, service, privacy and better everyday food, in India and the world.

![74% say they know their protein need, 44% can name it, 30% eat at least 41 g a day](figures/protein_knowledge.svg)

*Knowing and doing are different things. Survey of 1,250 adults in Delhi, Mumbai, Bengaluru, Kolkata and Kochi, paid for by PepsiCo India.*

## In short

| figure | check |
| --- | --- |
| 70% of adults in five Indian cities eat less than 41 g of protein a day | corrected |
| 90% of Indian Gen Z want protein in familiar foods | corrected |
| 67% of US Gen Z consider resale value before they buy | confirmed |
| 82% of US Gen Z trust a company more if its ads show real customers (an older figure) | corrected |
| 67% of consumers do not buy without strong perceived value | not checked |

Of the 23 figures in [`data/claims.csv`](data/claims.csv), 9 were confirmed, 4 were corrected and 10 were not checked.

## Read

- **[Text](docs/survey.md)**: the full text with 8 sources
- **[Methods](docs/methods.md)**: the mathematics, step by step
- **[Corrections](docs/corrections.md)**: what was changed and why
- **[Interactive page](docs/index.html)**: search the figures and try the two calculators (download the file and open it in a browser)

## Use the code

Python 3.11 or later, no other packages needed.

```bash
git clone https://github.com/lunganlungpg/youth-consumer-needs.git
cd youth-consumer-needs
pip install -e .
```

```python
import youthneeds as ys

low, high = ys.wilson(0.74, 1250)
print(f"74% of 1,250 answers: {low:.1%} to {high:.1%}")

low, high = ys.difference(0.65, 625, 0.58, 625)
print(f"65% against 58%, 625 answers each: {100 * low:.1f} to {100 * high:.1f} points more")

print(ys.sample_size(0.03), "answers for a margin of 3 points")
```

```text
74% of 1,250 answers: 71.5% to 76.4%
65% against 58%, 625 answers each: 1.6 to 12.3 points more
1068 answers for a margin of 3 points
```

| file | contents |
| --- | --- |
| [`proportions.py`](src/youthneeds/proportions.py) | intervals, sample size, difference of two groups |
| [`claims.py`](src/youthneeds/claims.py) | reads the table of figures |

The same functions exist in [R](R/functions.R) and [Kotlin](kotlin/src/main/kotlin/youthneeds). All are tested against [the same values](results/reference.csv).

```mermaid
flowchart LR
    T[Text] --> C[data/claims.csv]
    C --> P[Python package]
    P --> K[results/checks.csv]
    P --> F[figures]
    P --> W[docs/index.html]
    P --> V[results/reference.csv]
    V --> R[R]
    V --> J[Kotlin]
```

## Reproduce

```bash
pip install -r requirements.txt && pip install -e ".[dev]"
python scripts/make_results.py    # results and page data
python scripts/make_figures.py
pytest
Rscript R/check.R                 # base R only
cd kotlin && ./gradlew test run   # Java 17 or later
```

To add a figure, add a line to `data/claims.csv` and run the first two scripts again.

## Good to know

This is a desk survey: nobody was interviewed for it. Many figures come from companies with something to sell, and 10 key figures were not checked. Nothing here is financial or medical advice.

## Citation and licence

Cite with [`CITATION.cff`](CITATION.cff). Released under the [MIT licence](LICENSE). The figures quoted belong to the sources named next to them.
