Nearly six in ten of the world's workers, 58% in 2025, have informal jobs: work outside labour law and social protection, such as running an unregistered business, working on the family farm or holding a job with no formal contract. In sub-Saharan Africa and South Asia the share is more than 85%; in North America it is 8%, and in northern, southern and western Europe 4%. This dataset gives informal employment as a share of total employment, for all workers, men and women and by sector, for 147 countries and the world's regions, from the International Labour Organization.

## What stands out

- **In some countries almost all work is informal**: 98.5% in Niger and 97.6% in Chad (2022), against about 1% in Switzerland (2024).
- **Some of the world's largest workforces are mostly informal**: 87% of workers in India and 93% in Nigeria in 2025, against 36% in Brazil.
- **The global share fell from 60% in 2005 to 57% in 2019, then rose again** to 58% by 2025, by ILO estimates.

## Data

- `data/informal-employment.csv`: one row per country or region and year: informal employment as a share of all employment, for everyone, men and women, and for agriculture, industry and services, with the ILOSTAT source code and status flag.

Country figures come from household surveys, often labour force surveys, in the years each country ran one, so years differ by country and some latest figures are a decade old. World and regional figures are ILO estimates, including projections to 2027. The series uses the ILO's earlier international definition of informal employment (from the 13th International Conference of Labour Statisticians); figures under the 2023 standard will differ. Figures may also differ from those countries publish themselves because of differences in sources.

## Source and licence

International Labour Organization, ILOSTAT, [SDG indicator 8.3.1: Proportion of informal employment in total employment by sex and economic activity](https://rplumber.ilo.org/data/indicator/?id=SDG_0831_SEX_ECO_RT_A&format=.csv) (SDG_0831_SEX_ECO_RT_A), last updated 18 December 2026. The ILO's [Rights and permissions](https://www.ilo.org/rights-and-permissions) page says that from 3 May 2023 its databases and datasets are covered by the Creative Commons CC BY 4.0 licence. Source: International Labour Organization, ILOSTAT. This is not an ILO product.

## Upkeep

Updated annually. ILOSTAT adds survey results as countries publish them; a GitHub Actions job checks monthly, rebuilds the file with `python3 scripts/build.py` (standard library only), runs a data check (no empty, shrunken or reshaped file) and commits to the main branch if it passes. The figures quoted above are from the December 2026 update.
