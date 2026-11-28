# Methodology and scoring rules

## 1. Match Results

- Aggregate player totals by player name across all batting innings.
- Strike rate is recalculated as `sum(runs) / sum(balls faced) * 100`; Q2 includes only players with at least 50 balls faced.
- Boundary runs are `4 × fours + 6 × sixes`.
- Team win totals are counted at unique match/team level to avoid multiplying each win by the number of batsmen in the innings.
- Cricket overs are converted to balls: 3.5 overs means 3 × 6 + 5 = 23 legal balls. Economy is `runs conceded / (balls / 6)`.
- Player Performance Score (0-100) is a weighted sum of percentile ranks: runs 40%, strike rate 25%, boundary runs 25%, balls faced 10%.
- Match Impact Score for players with batting runs and bowling wickets: runs 25%, wickets 25%, strike rate 15%, lower economy 15%, boundary runs 10%, batting win rate 10%. Each component is ranked by percentile.

## 2. Mobile Sales

- Colour listings are collapsed by brand, model, RAM and storage; mean selling price, original price and rating are used for each model variant. Ratings of 0 are treated as unrated, and RAM/storage are converted into GB (1 TB = 1024 GB; 1024 MB = 1 GB).
- Discount amount = `max(original price - selling price, 0)`.
- Discount percentage = `discount amount / original price × 100`.
- Q8 configuration balance = 50% rating percentile + 50% inverse-price percentile.
- Q9 value-for-money score gives equal 20% weight to rating, discount percentage, storage, RAM and inverse selling price after min-max normalization. Missing rating, discount or specification components receive zero credit; Q8 ignores configurations where RAM or storage cannot be parsed.
- Since no Good Product label is included, Q10 creates a proxy target: a variant is Good Product when its mean rating is at least the dataset median and its mean selling price is at most the dataset median. Correlation analysis against this constructed label is partly circular, so it is descriptive only.

## 3. Fast Food

- Menu counts use distinct item names.
- Q8 restaurant score = 50% inverse average-calorie percentile + 50% average-protein percentile.
- Health Risk Score (0-100): min-max normalized calories 20%, total fat 20%, saturated fat 20%, trans fat 15%, cholesterol 10%, and sodium 15%. Higher is worse relative to this dataset.
- Restaurant health score equally averages eight normalized components: lower calories, total fat, sugar and sodium; higher fibre, protein, vitamin A, vitamin C and calcium. Missing values in these score components are filled with the overall median for the relevant nutrient.
- These composite scores are custom educational methods; they are not a clinical health assessment.

## Data limitations

- Match data does not contain a unique match ID. Grouping uses date plus the two participating teams.
- Player batting-run totals may not include extras when estimating team innings runs from player rows.
- Fast Food may contain only one class in its `salad` field. In that case, a Salad-versus-Other comparison cannot be inferred.
- Mobile source data is a public listing snapshot. It is not proof of actual units sold or live current prices.
