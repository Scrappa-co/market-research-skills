# Market research skills

This repository holds skills for AI agents. A skill is one text file: `skills/<name>/SKILL.md`. The data comes from the Scrappa API.

## How to use the skills

- Read the `SKILL.md` that fits the request and follow it.
- The API key is in the environment variable `SCRAPPA_API_KEY`. Never print it.

## How to change a skill

- The folder name and `name` in the header are the same. `description` says what the skill does and when to use it, in quotes.
- Write a workflow with a clear result, not a list of endpoints. `scrappa-api` finds every other endpoint.
- Only text and `curl` calls to `scrappa.co`. No programs and no other downloads.
- Take paths, parameters and fields from the docs: https://scrappa.co/docs. Test the skill with a real request before you commit.
- The section `## Rules` is the same in every skill. Change it in all files.
- Results in `examples/` are real and shortened. No names of reviewers, no private data, no keys.
- Every link to scrappa.co for people has `utm_source=github&utm_medium=repo&utm_campaign=market-research-skills`.

## Check

```bash
python3 .github/scripts/check.py
```
