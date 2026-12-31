# Market research skills for AI agents

Ready workflows for Claude Code, Codex, Cursor and other agents that read `SKILL.md`. They check the traffic, ads and reviews of a competitor, or list the businesses of a city, and write a report with sources. The data comes from the [Scrappa API](https://scrappa.co/?utm_source=github&utm_medium=repo&utm_campaign=market-research-skills).

```bash
npx skills add Scrappa-co/market-research-skills
export SCRAPPA_API_KEY="YOUR_API_KEY"
```

[Get a free API key](https://scrappa.co/register?utm_source=github&utm_medium=repo&utm_campaign=market-research-skills): 500 requests every month, no card needed. Codex asks before it uses the network: allow the requests to `scrappa.co`.

| Skill | Ask your agent | You get | Requests | Real result |
|---|---|---|---|---|
| [`website-traffic-check`](skills/website-traffic-check) | "How much traffic do these five shops have, and from where?" | Table of visits, trend, sources and countries | 1 per website, 6 to find competitors | [Example](examples/website-traffic-check.md) |
| [`competitor-ad-check`](skills/competitor-ad-check) | "Which Facebook ads has this brand run the longest?" | Longest-running ads, offers and landing pages | 3 to 6 per brand | [Example](examples/competitor-ad-check.md) |
| [`local-business-list`](skills/local-business-list) | "List dentists in Austin with a rating above 4.5" | CSV with address, phone, website and rating | 1 per search | [Example](examples/local-business-list.md) |
| [`review-analysis`](skills/review-analysis) | "What do customers of this shop complain about?" | Main complaints and praise with quotes | 5 to 7 per company | [Example](examples/review-analysis.md) |
| [`competitor-report`](skills/competitor-report) | "Compare us with these three competitors" | One report from traffic, ads and reviews | about 10 per company | [Example](examples/competitor-report.md) |
| [`scrappa-api`](skills/scrappa-api) | Any other public web data | The right endpoint out of more than 3,000 | 1 or more | [Example](examples/scrappa-api.md) |

> Unofficial. Not affiliated with Similarweb, Meta, Google or Trustpilot. Public data only: no login, no private accounts.

## Price

After the free requests you can buy a credit pack once, without a subscription: from $10 for 33,000 credits, excluding VAT. Failed requests are free. [Pricing](https://scrappa.co/pricing?utm_source=github&utm_medium=repo&utm_campaign=market-research-skills)

## More examples

curl, Python and Node guides: [Google Maps](https://github.com/Scrappa-co/google-maps-api), [Similarweb](https://github.com/Scrappa-co/similarweb-api), [Facebook Ad Library](https://github.com/Scrappa-co/facebook-ad-library-api), [YouTube](https://github.com/Scrappa-co/youtube-api), [Instagram](https://github.com/Scrappa-co/instagram-api)

## License

MIT
