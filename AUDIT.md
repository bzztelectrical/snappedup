# Audit

## 1 January 2027, first audit (15:10)
Mark: 4 out of 10. Findings, checked against the code: ChatGPT linked us in 8 of 48 searches (CheckedDeals 27). Needed for £1,000 a week: about 650 clicks a day against 58 now.

| Order | Due | Test | State |
|---|---|---|---|
| Old-price claims out of notes, daily posts and spotlights; gate widened | 2 Jan | tools/audit_checks.py finds 0 | DONE 1 Jan 16:00 |
| No "no price today" openings, no old prices on out-of-stock cards | 2 Jan | both 0 | DONE 1 Jan 16:00 |
| Product pages use our own names and notes, no shared headings, no ticker | 3 Jan | 0 shared headings; every product with a real note shows it (1,894; the rest only hold boilerplate) | DONE 1 Jan 16:00 |
| One clean test, no other site-wide change, 3 to 10 Jan | 10 Jan | linked in 6 of 30 runs | OPEN |
| Pace to 1 February, with the next thing to scale (owner keeps the date, 1 Jan 16:08) | 11 Jan | week averages 207 clicks a day | OPEN |
| Comparison tables that leave out the page's own first pick (20 of 146) | 3 Jan | 0 | DONE 1 Jan 16:00 |
| Longer product titles stored (80 characters cuts off the model) | 3 Jan | titles kept to 200 characters without changing page addresses | CODE DONE 1 Jan; fills in at the next price run |
| "Daily deals" in the menu: newest is 4 December | 3 Jan | removed from the menu or made current | DONE 1 Jan 16:00 (removed) |
| Stop new guides, including one a day | now | guide count stays at 1,114 | LOCKED |
