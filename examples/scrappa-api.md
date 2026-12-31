# Example: scrappa-api

Real answer from Claude Code on 2026-12-31, shortened. 2 requests, 2 credits.

> Show the price history of the Sony WH-1000XM5 on Geizhals

The Sony WH-1000XM5 in black costs 168.00 EUR on Geizhals Germany (2026-12-30), close to its lowest price ever of 166.99 EUR. Geizhals lists five versions. This is the black one, the first result of the search.

| Year | Lowest | Average | Highest | Last day |
|---|---|---|---|---|
| 2022 | 295.00 | 364.09 | 419.00 | 318.90 |
| 2023 | 263.20 | 322.64 | 343.00 | 289.90 |
| 2024 | 249.00 | 286.00 | 324.99 | 274.98 |
| 2025 | 207.99 | 265.05 | 308.89 | 207.99 |
| 2026 | 166.99 | 196.43 | 217.49 | 168.00 |

Best price per day in EUR. The agent also wrote a CSV file with all 1,693 days since 2022-05-13.

Endpoints: `geizhals/search` and `geizhals/price-history`.
