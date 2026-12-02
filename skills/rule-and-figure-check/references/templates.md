# Templates and breach patterns

## Output shapes

```json
{"figure_checks": [
  {"segment": "<who stated it, or the item ID>", "claim_quote": "<exact words>",
   "verdict": "contradicts | consistent | unverifiable",
   "reference_quote": "<exact words, or empty when unverifiable>",
   "reference_file": "<file or section name, or empty>",
   "note": "<one line on the difference>"}],
 "rule_flags": [
  {"segment": "<who or item ID>", "item_quote": "<exact words>",
   "rule_id": "<as written, or empty>", "rule_quote": "<exact words of the rule>",
   "why": "<one sentence>", "reframe": "<compliant wording that keeps the need>"}]}
```

## Breach patterns worth looking for

Look for these only when a supplied rule covers them.

| Pattern | Typical trigger words | Typical reframe |
|---|---|---|
| Promise where only an estimate is allowed | guaranteed, will save, you will pay, always | estimated, typically, as a range with assumptions |
| Figure without required source or date | a number with no "source" or "as of" | add the source name and the date it was taken |
| Personal data beyond what is allowed | store, remember, profile, track | process on the device, ask each time, store only what the rule allows |
| Unapproved data source | a named feed, scraped site, third-party list | use an approved source; flag the gap if none exists |
| Forbidden comparison | named competitors, "cheaper than" | compare against the organisation's own options or a neutral benchmark |
| Accessibility rule | colour-only status, images of text | text labels, contrast that meets the stated level |
| Approval lead time | a launch date inside the stated sign-off period | move the date or reduce scope; name the approval |
