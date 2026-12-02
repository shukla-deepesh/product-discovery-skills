# Calibrating WSJF inputs

WSJF (weighted shortest job first) ranks work by cost of delay divided by job size:

```
cost_of_delay = value + time_criticality + risk_opportunity
wsjf = cost_of_delay / job_size
```

The arithmetic belongs in code or a spreadsheet. This page is about choosing the four inputs well.

## Scale

Use 1, 2, 3, 5, 8, 13, 20. The gaps grow because confidence falls as numbers grow; arguing between 8 and 9 is not useful.

## Relative scoring

1. For each input, find the epic with the smallest amount of it and give it 1 (or 2 if nothing is truly minimal).
2. Score every other epic against that anchor, one input at a time across all epics, not one epic at a time across all inputs. This keeps each column consistent.
3. Expect spread. If every epic gets the same score in a column, that column is not helping the ranking.

## Input-by-input prompts

- **value**: If only this epic shipped, how much would the main user and the organisation gain?
- **time_criticality**: Is there a date after which this loses value (a launch, a season, a regulation)? Is value lost each week it waits?
- **risk_opportunity**: Does it remove a technical, legal or data risk others depend on? Does it unlock later options?
- **job_size**: Relative effort, including testing and approvals. Not a time estimate.

## Common traps

- Scoring a shared core low on value because users do not see it: its risk_opportunity is usually high.
- Scoring compliance work low because it is not a feature: time criticality is often high when an approval lead time sits before launch.
- Hiding uncertainty in job size: if size is unknown, say so in score_reasons and propose a spike.
