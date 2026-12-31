# Example: local-business-list

Real answer from Claude Code on 2026-12-31, shortened. 1 request.

> List bakeries in Leipzig

The file `bakeries-leipzig.csv` has 164 bakeries with address, phone, website, rating and number of reviews. These are the largest three by reviews:

| Name | Rating | Reviews | Address |
|---|---|---|---|
| LUKAS Bäcker | 4.2 | 2,063 | Grimmaische Str. 29, 04109 Leipzig |
| LUKAS Bäcker | 4.2 | 1,245 | Brühl 1, 04109 Leipzig |
| Bakeries Göbecke GbR | 4.7 | 1,049 | Hans-Poeche-Straße 13, 04103 Leipzig |

Google Maps returned 173 places. 9 were removed: 6 without the category "Bakery" and 3 with another main business.

- Average rating: 4.16
- Without a website: 28 of 164 (17.1%)
- Most reviews: LUKAS Bäcker, Grimmaische Str. 29

The agent searched for "Bäckerei in Leipzig". The English word "bakery" found fewer bakeries. Google Maps shows only a part of all businesses in a large city.
