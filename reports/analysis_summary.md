# Data Science Lab Project - Analysis Summary

Generated: 2026-11-28 19:59 IST

This report contains the first five rows of each question's result table. Complete result tables are saved as CSV files under `results/` and charts under `results/figures/`.

## Section 1 - Match Results Dataset

### Q1 Top 10 batsmen by total runs

| Player | total_runs | innings | balls_faced | fours | sixes |
| --- | --- | --- | --- | --- | --- |
| Sahibzada Farhan | 383 | 5 | 235 | 37 | 18 |
| Brian Bennett | 277 | 5 | 204 | 31 | 6 |
| Aiden Markram (c) | 236 | 5 | 137 | 26 | 9 |
| Suryakumar Yadav (c) | 231 | 5 | 146 | 25 | 11 |
| Shimron Hetmyer | 221 | 6 | 121 | 15 | 17 |

### Q2 Top 10 strike rates (minimum 50 balls)

| Player | total_runs | innings | balls_faced | fours | sixes | strike_rate |
| --- | --- | --- | --- | --- | --- | --- |
| Mitchell Marsh | 118 | 2 | 60 | 15 | 6 | 196.67 |
| Fakhar Zaman | 109 | 2 | 58 | 11 | 6 | 187.93 |
| KamIndiau Mendis | 101 | 4 | 54 | 10 | 4 | 187.04 |
| Sherfane Rutherford | 145 | 4 | 78 | 9 | 11 | 185.90 |
| LorCanada Tucker (c)? | 94 | 1 | 51 | 10 | 4 | 184.31 |

### Q3 Leading boundary hitters

| Player | count | total_runs | boundary_type |
| --- | --- | --- | --- |
| Sahibzada Farhan | 37 | 383 | Fours |
| Brian Bennett | 31 | 277 | Fours |
| Aiden Markram (c) | 26 | 236 | Fours |
| Suryakumar Yadav (c) | 25 | 231 | Fours |
| Pathum Nissanka | 22 | 207 | Fours |

### Q4 Teams ranked by match wins

| Team | matches_recorded | matches_won | win_rate_pct |
| --- | --- | --- | --- |
| South Africa | 6 | 6 | 100.00 |
| India | 6 | 5 | 83.33 |
| West Indies | 6 | 5 | 83.33 |
| Pakistan | 6 | 4 | 66.67 |
| England | 4 | 3 | 75.00 |

### Q5 Highest run scorer in each match

| Date | Match | Player | Team | Vs | runs_scored |
| --- | --- | --- | --- | --- | --- |
| 10.2.26 | 10.2.26 \| New Zealand vs UAE | Tim Seifert ? | New Zealand | UAE | 89 |
| 10.2.26 | 10.2.26 \| Pakistan vs USA | Sahibzada Farhan | Pakistan | USA | 73 |
| 11.2.26 | 11.2.26 \| Afganisthan vs South Africa | Rahmanullah Gurbaz ? | Afganisthan | South Africa | 84 |
| 11.2.26 | 11.2.26 \| England vs West Indies | Sherfane Rutherford | West Indies | England | 76 |
| 11.2.26 | 11.2.26 \| Afganistan vs South Africa | Ryan Rickelton | South Africa | Afganistan | 61 |

### Q6 Batting first versus chasing

| situation | innings_count | average_team_runs | total_wins | win_rate_pct |
| --- | --- | --- | --- | --- |
| Batting first | 45 | 175.02 | 23.00 | 51.11 |
| Chasing | 44 | 151.70 | 21.00 | 47.73 |

### Q7 Top 10 bowlers by wickets

| Bowler | wickets | runs_conceded | balls_bowled | bowling_innings | mean_match_economy | average_economy_rate |
| --- | --- | --- | --- | --- | --- | --- |
| Shadley van Schalkwyk | 13.00 | 101.00 | 89.00 | 4 | 6.85 | 6.81 |
| Lungi Ngidi | 11.00 | 136.00 | 120.00 | 5 | 6.80 | 6.80 |
| Marco Jansen | 11.00 | 184.00 | 119.00 | 5 | 9.25 | 9.28 |
| Usman Tariq | 10.00 | 141.00 | 117.00 | 5 | 7.16 | 7.23 |
| Blessing Muzarabani | 10.00 | 118.00 | 96.00 | 4 | 7.38 | 7.38 |

### Q8 Players with most boundary runs and strike rate

| Player | total_runs | fours | sixes | balls_faced | runs_from_boundaries | strike_rate |
| --- | --- | --- | --- | --- | --- | --- |
| Sahibzada Farhan | 383 | 37 | 18 | 235 | 256 | 162.98 |
| Suryakumar Yadav (c) | 231 | 25 | 11 | 146 | 166 | 158.22 |
| Shimron Hetmyer | 221 | 15 | 17 | 121 | 162 | 182.64 |
| Brian Bennett | 277 | 31 | 6 | 204 | 160 | 135.78 |
| Aiden Markram (c) | 236 | 26 | 9 | 137 | 158 | 172.26 |

### Q9 Top 20 batsmen by Player Performance Score

| Player | runs | balls | fours | sixes | strike_rate | boundary_runs | performance_score | runs_score | strike_rate_score | boundary_score | balls_score |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shimron Hetmyer | 221 | 121 | 15 | 17 | 182.64 | 162 | 97.16 | 98.67 | 92.36 | 99.34 | 97.67 |
| Aiden Markram (c) | 236 | 137 | 26 | 9 | 172.26 | 158 | 96.23 | 99.34 | 87.71 | 98.67 | 99.00 |
| Ryan Rickelton | 197 | 111 | 17 | 11 | 177.48 | 134 | 95.91 | 97.67 | 90.37 | 98.34 | 96.68 |
| Sahibzada Farhan | 383 | 235 | 37 | 18 | 162.98 | 256 | 95.51 | 100.00 | 82.06 | 100.00 | 100.00 |
| Finn Allen | 189 | 109 | 14 | 12 | 173.39 | 128 | 95.27 | 97.34 | 89.04 | 98.01 | 95.68 |

### Q10 Top 10 all-rounders by Match Impact Score

| Player | runs | balls | fours | sixes | batting_win_rate | strike_rate | boundary_runs | wickets | economy_rate | match_impact_score | runs_pct | wickets_pct | strike_rate_pct | economy_rate_pct | boundary_runs_pct | batting_win_rate_pct |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Jason Holder | 104 | 59 | 5 | 10 | 0.75 | 176.27 | 80 | 8.00 | 8.74 | 83.90 | 92.38 | 91.43 | 89.52 | 46.67 | 93.33 | 81.90 |
| George Dockrell | 85 | 45 | 4 | 7 | 0.33 | 188.89 | 58 | 4.00 | 6.00 | 81.29 | 89.52 | 59.05 | 95.24 | 96.19 | 89.52 | 64.76 |
| Azmatullah Omarzai | 76 | 45 | 5 | 5 | 0.33 | 168.89 | 50 | 8.00 | 8.11 | 81.19 | 85.71 | 91.43 | 84.76 | 60.00 | 87.14 | 64.76 |
| Hardik Pandya | 160 | 101 | 9 | 12 | 0.83 | 158.42 | 108 | 5.00 | 8.43 | 80.86 | 98.10 | 69.52 | 79.05 | 55.24 | 98.10 | 90.00 |
| Romario Shepherd | 80 | 51 | 3 | 8 | 0.75 | 156.86 | 60 | 6.00 | 8.17 | 78.71 | 87.14 | 77.14 | 77.62 | 58.10 | 90.95 | 81.90 |

## Section 2 - Mobile Sales Dataset

### Q1 Mobile brands with the most distinct models

| Brand | model_count | listing_count |
| --- | --- | --- |
| SAMSUNG | 205 | 695 |
| Nokia | 82 | 212 |
| OPPO | 73 | 243 |
| LG | 64 | 99 |
| GIONEE | 61 | 129 |

### Q2 Top 10 mobile models by selling price

| Brand | Model | Memory | Storage | Memory_GB | Storage_GB | selling_price | original_price | rating | discount_amount | discount_pct | listings |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Apple | iPhone 13 Pro Max | 6 GB | 1 TB | 6.00 | 1,024.00 | 179,900.00 |  |  |  |  | 4 |
| SAMSUNG | Fold 2 5G | 12 GB | 256 GB | 12.00 | 256.00 | 169,999.00 |  |  |  |  | 1 |
| Apple | iPhone 13 Pro | 6 GB | 1 TB | 6.00 | 1,024.00 | 169,900.00 |  |  |  |  | 4 |
| Apple | iPhone 13 Pro Max | 6 GB | 512 GB | 6.00 | 512.00 | 159,900.00 |  |  |  |  | 4 |
| SAMSUNG | Galaxy Z Fold3 5G | 12 GB | 512 GB | 12.00 | 512.00 | 157,999.00 | 179,999.00 | 4.40 | 22,000.00 | 12.22 | 2 |

### Q3 Average selling price by brand

| Brand | average_selling_price | products |
| --- | --- | --- |
| Apple | 82,879.67 | 24 |
| Google Pixel | 60,307.56 | 9 |
| IQOO | 37,656.67 | 1 |
| HTC | 29,329.33 | 2 |
| vivo | 23,923.01 | 25 |

### Q4 Average discount by brand

| Brand | average_discount_pct | average_discount_amount | products |
| --- | --- | --- | --- |
| Google Pixel | 59.99 | 17,990.00 | 9 |
| LG | 39.27 | 11,660.47 | 64 |
| GIONEE | 36.30 | 4,431.62 | 61 |
| Lenovo | 34.33 | 3,901.76 | 55 |
| Motorola | 27.98 | 10,594.78 | 50 |

### Q5 Highest average brand ratings and price

| Brand | average_rating | average_selling_price | products |
| --- | --- | --- | --- |
| Apple | 4.55 | 82,879.67 | 24 |
| Google Pixel | 4.52 | 60,307.56 | 9 |
| IQOO | 4.40 | 37,656.67 | 1 |
| realme | 4.38 | 15,779.07 | 54 |
| vivo | 4.35 | 23,923.01 | 25 |

### Q6 Storage capacity versus selling price

| Storage_GB | average_selling_price | median_selling_price | models |
| --- | --- | --- | --- |
| 0.00 | 2,925.00 | 2,925.00 | 1.00 |
| 0.00 | 1,949.00 | 1,949.00 | 2.00 |
| 0.00 | 2,204.67 | 2,290.00 | 2.00 |
| 0.00 | 2,377.33 | 2,340.00 | 2.00 |
| 0.00 | 2,282.00 | 2,282.00 | 1.00 |

### Q7 Top discount amounts and percentages

| Brand | Model | Memory | Storage | Memory_GB | Storage_GB | selling_price | original_price | rating | discount_amount | discount_pct | listings |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Motorola | Razr | 6 GB | 128 GB | 6.00 | 128.00 | 74,999.00 | 149,999.00 | 3.80 | 75,000.00 | 50.00 | 2 |
| Motorola | Razr 5G | 8 GB | 256 GB | 8.00 | 256.00 | 89,999.00 | 149,999.00 | 4.00 | 60,000.00 | 40.00 | 1 |
| ASUS | ROG | 8 GB | 128 GB | 8.00 | 128.00 | 26,499.00 | 83,999.00 | 4.30 | 57,500.00 | 68.45 | 1 |
| LG | Wing | 8 GB | 128 GB | 8.00 | 128.00 | 29,999.00 | 80,000.00 | 4.20 | 50,001.00 | 62.50 | 2 |
| Apple | iPhone XS Max | 4 GB | 256 GB | 4.00 | 256.00 | 78,999.00 | 124,900.00 | 4.60 | 45,901.00 | 36.75 | 3 |

### Q8 Best balance of memory, storage, price and rating

| Memory | Storage | Memory_GB | Storage_GB | average_selling_price | average_rating | products | rating_score | price_score | balance_score |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 100 MB | 100 MB | 0.10 | 0.10 | 1,949.00 | 5.00 | 1 | 100.00 | 90.45 | 95.22 |
| 0 MB | Expandable Upto 16 GB | 0.00 | 16.00 | 1,882.00 | 4.30 | 1 | 65.85 | 93.26 | 79.56 |
| 10 MB | 2 MB | 0.01 | 0.00 | 2,290.00 | 4.30 | 1 | 65.85 | 85.39 | 75.62 |
| 10 MB | 1 MB | 0.01 | 0.00 | 1,949.00 | 4.25 | 2 | 57.93 | 90.45 | 74.19 |
| 4 MB | 8 MB | 0.00 | 0.01 | 1,612.50 | 4.20 | 1 | 50.61 | 97.75 | 74.18 |

### Q9 Top 10 best value for money models

| Brand | Model | Memory | Storage | Memory_GB | Storage_GB | selling_price | original_price | rating | discount_amount | discount_pct | listings | rating_component | discount_component | storage_component | memory_component | price_component | value_score |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ASUS | ROG | 8 GB | 128 GB | 8.00 | 128.00 | 26,499.00 | 83,999.00 | 4.30 | 57,500.00 | 68.45 | 1 | 73.08 | 96.94 | 12.50 | 25.00 | 85.75 | 58.65 |
| LG | Wing | 8 GB | 128 GB | 8.00 | 128.00 | 29,999.00 | 80,000.00 | 4.20 | 50,001.00 | 62.50 | 2 | 69.23 | 88.51 | 12.50 | 25.00 | 83.79 | 55.81 |
| LG | G8X | 6 GB | 128 GB | 6.00 | 128.00 | 27,990.00 | 70,000.00 | 4.40 | 42,010.00 | 60.01 | 1 | 76.92 | 84.99 | 12.50 | 18.75 | 84.91 | 55.62 |
| Motorola | Z2 Force | 6 GB | 64 GB | 6.00 | 64.00 | 14,999.00 | 44,999.00 | 4.10 | 30,000.00 | 66.67 | 1 | 65.38 | 94.42 | 6.25 | 18.75 | 92.17 | 55.40 |
| GIONEE | Marathon M5 Plus | 3 GB | 64 GB | 3.00 | 64.00 | 11,832.33 | 28,099.00 | 4.10 | 19,600.00 | 69.75 | 3 | 65.38 | 98.79 | 6.25 | 9.38 | 93.95 | 54.75 |

### Q10 Factors associated with the heuristic Good Product label

| factor | correlation_with_good_product | absolute_correlation |
| --- | --- | --- |
| rating | 0.26 | 0.26 |
| selling_price | -0.20 | 0.20 |
| discount_amount | -0.18 | 0.18 |
| Storage_GB | -0.12 | 0.12 |
| Memory_GB | -0.09 | 0.09 |

### Q10 Label definition and threshold

| label | rule | median_rating_threshold | median_selling_price_threshold | good_product_count | variant_count |
| --- | --- | --- | --- | --- | --- |
| Good_Product | average rating >= dataset median AND average selling price <= dataset median | 4.30 | 13,990.00 | 182 | 1172 |

## Section 3 - Fast Food Dataset

### Q1 Restaurants with most menu items

| restaurant | food_item_count |
| --- | --- |
| Taco Bell | 113 |
| Subway | 94 |
| Burger King | 70 |
| Mcdonalds | 57 |
| Arbys | 55 |

### Q2 Top 10 highest-calorie food items

| restaurant | item | calories |
| --- | --- | --- |
| Mcdonalds | 20 piece Buttermilk Crispy Chicken Tenders | 2,430.00 |
| Mcdonalds | 40 piece Chicken McNuggets | 1,770.00 |
| Mcdonalds | 10 piece Sweet N' Spicy Honey BBQ Glazed Tenders | 1,600.00 |
| Burger King | American Brewhouse King | 1,550.00 |
| Mcdonalds | 12 piece Buttermilk Crispy Chicken Tenders | 1,510.00 |

### Q3 Average calories by restaurant

| restaurant | average_calories | items |
| --- | --- | --- |
| Mcdonalds | 640.35 | 57 |
| Sonic | 631.70 | 53 |
| Burger King | 608.57 | 70 |
| Arbys | 532.73 | 55 |
| Dairy Queen | 520.24 | 42 |

### Q4 Average protein by restaurant

| restaurant | average_protein | items |
| --- | --- | --- |
| Mcdonalds | 40.30 | 57 |
| Chick Fil-A | 31.70 | 27 |
| Subway | 30.70 | 94 |
| Burger King | 30.01 | 70 |
| Arbys | 29.25 | 55 |

### Q5 Average total fat by restaurant

| restaurant | average_total_fat | items |
| --- | --- | --- |
| Sonic | 37.64 | 53 |
| Burger King | 36.81 | 70 |
| Mcdonalds | 31.81 | 57 |
| Dairy Queen | 28.86 | 42 |
| Arbys | 26.98 | 55 |

### Q6 Food items with highest sugar

| restaurant | item | sugar | calories |
| --- | --- | --- | --- |
| Mcdonalds | 10 piece Sweet N' Spicy Honey BBQ Glazed Tenders | 87.00 | 1,600.00 |
| Mcdonalds | 6 piece Sweet N' Spicy Honey BBQ Glazed Tenders | 52.00 | 960.00 |
| Burger King | Chicken, Apple & Cranberry Salad w/ Crispy Chicken | 37.00 | 700.00 |
| Subway | Footlong Sweet Onion Chicken Teriyaki | 36.00 | 760.00 |
| Mcdonalds | 4 piece Sweet N' Spicy Honey BBQ Glazed Tenders | 35.00 | 640.00 |

### Q7 Salad versus other nutritional comparison

| salad | item_count | average_calories | average_total_fat | average_carbs | average_protein |
| --- | --- | --- | --- | --- | --- |
| Other | 503 | 531.97 | 26.66 | 45.70 | 27.95 |

### Q8 Best low-calorie high-protein restaurant

| restaurant | average_calories | average_protein | items | low_calorie_score | protein_score | low_calorie_high_protein_score |
| --- | --- | --- | --- | --- | --- | --- |
| Chick Fil-A | 384.44 | 31.70 | 27 | 100.00 | 87.50 | 93.75 |
| Subway | 508.19 | 30.70 | 94 | 75.00 | 75.00 | 75.00 |
| Mcdonalds | 640.35 | 40.30 | 57 | 12.50 | 100.00 | 56.25 |
| Arbys | 532.73 | 29.25 | 55 | 50.00 | 50.00 | 50.00 |
| Taco Bell | 443.65 | 17.42 | 113 | 87.50 | 12.50 | 50.00 |

### Q9 Ten least healthy items by Health Risk Score

| restaurant | item | calories | total_fat | sat_fat | trans_fat | cholesterol | sodium | health_risk_score |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Burger King | American Brewhouse King | 1,550.00 | 126.00 | 47.00 | 8.00 | 805.00 | 1,820.00 | 80.03 |
| Mcdonalds | 20 piece Buttermilk Crispy Chicken Tenders | 2,430.00 | 141.00 | 24.00 | 2.00 | 475.00 | 6,080.00 | 74.86 |
| Sonic | Super Sonic Bacon Double Cheeseburger (w/mayo) | 1,280.00 | 92.00 | 36.00 | 4.00 | 260.00 | 1,630.00 | 53.55 |
| Sonic | Super Sonic Double Cheeseburger W/ Mayo | 1,220.00 | 87.00 | 34.00 | 4.00 | 245.00 | 1,520.00 | 51.03 |
| Mcdonalds | 40 piece Chicken McNuggets | 1,770.00 | 107.00 | 18.00 | 0.50 | 295.00 | 3,370.00 | 50.26 |

### Q10 Restaurant health ranking

| restaurant | average_health_score | items | average_calories | average_total_fat | average_sugar | average_sodium | average_fiber | average_protein | average_vit_a | average_vit_c | average_calcium |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Subway | 47.29 | 94 | 508.19 | 18.71 | 10.19 | 1,285.90 | 6.62 | 30.70 | 22.69 | 42.49 | 39.37 |
| Taco Bell | 44.96 | 113 | 443.65 | 20.90 | 3.70 | 1,013.91 | 5.71 | 17.42 | 10.42 | 8.77 | 21.09 |
| Chick Fil-A | 43.86 | 27 | 384.44 | 16.15 | 4.15 | 1,151.48 | 2.37 | 31.70 | 12.04 | 13.78 | 11.96 |
| Mcdonalds | 42.91 | 57 | 640.35 | 31.81 | 11.07 | 1,437.89 | 3.23 | 40.30 | 33.72 | 18.30 | 20.60 |
| Dairy Queen | 41.83 | 42 | 520.24 | 28.86 | 6.36 | 1,181.79 | 2.83 | 24.83 | 12.57 | 6.38 | 17.69 |


## Methodology and interpretation notes

### Section 1 - Match Results Dataset

- Strike rate is recalculated from aggregate runs and balls faced; players must have faced at least 50 balls for Q2.
- For Q4, a team's win is counted once per unique match/team rather than once per player row.
- A match is keyed by the listed date plus the unordered pair of teams. If the source contains same-day duplicate fixtures with the same teams, the source has no match ID to distinguish them.
- Q6 uses the TeamBat sheet team-summary rows (where opponent is blank), which contain the recorded team total and match win flag. One non-binary Chase/Win summary row is excluded as invalid.
- Bowling economy is recalculated from runs conceded and legal balls after converting cricket over notation (e.g. 3.5 = 23 balls).
- Q9 uses percentile ranks: runs 40%, strike rate 25%, boundary runs 25%, balls faced 10%.
- Q10 includes players with both at least one recorded run and one wicket. Match Impact Score weights runs 25%, wickets 25%, strike rate 15%, inverse economy 15%, boundary runs 10%, and batting win rate 10%.
### Section 2 - Mobile Sales Dataset

- The public dataset uses Flipkart mobile listings and has Brand, Model, Memory, Storage, Rating, Selling Price and Original Price fields.
- Duplicate colour listings are collapsed to Brand + Model + Memory + Storage variants using mean price/rating; Q1 counts distinct model names per brand. Ratings of 0 are treated as unrated.
- Memory and storage values are converted to GB (1 TB = 1024 GB; 1024 MB = 1 GB). Q8 excludes variants without a parseable RAM or storage value.
- Discount amount = max(Original Price - Selling Price, 0); discount percentage = discount amount / Original Price × 100. Missing original prices remain missing for discount calculations.
- Q8 balance score weights rating percentile and inverse selling-price percentile equally (50% each). Q9 value score equally weights rating, discount percentage, storage, RAM and inverse selling price after min-max normalization; missing rating/discount/specification values receive zero credit for that component.
- The source dataset does not contain a Good Product target column. Q10 creates an exploratory proxy: rating >= median rating AND selling price <= median selling price. Its correlations are therefore partly circular and must not be interpreted as independent predictive evidence.
### Section 3 - Fast Food Dataset

- The Health Risk Score is an educational, dataset-relative index (0-100) using min-max normalized calories 20%, total fat 20%, saturated fat 20%, trans fat 15%, cholesterol 10%, and sodium 15%. A higher score means higher relative risk within this dataset; it is not a medical standard.
- The overall restaurant health score equally averages nine min-max components: lower calories, total fat, sugar and sodium; higher fibre, protein, vitamin A, vitamin C and calcium. Missing nutrient values used in scoring are median-imputed across the dataset.
- Restaurant rankings are based on average menu-item metrics, not sales, serving sizes, or how often customers order an item.
- Available values in the source 'salad' field: ['Other']. If only one category is present, Q7 cannot establish a salad-versus-other comparison from this file.
