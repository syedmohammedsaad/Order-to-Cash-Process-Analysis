# UAT Test Cases

| Test ID | Scenario | Expected result |
|---|---|---|
| UAT-01 | Valid order row loaded | Counted once |
| UAT-02 | Payment date blank | Classified as unpaid |
| UAT-03 | Payment date after due date | Paid-late flag true |
| UAT-04 | Payment on/before due date | Paid-late flag false |
| UAT-05 | Invoice date blank | Order-to-invoice days remains null |
| UAT-06 | Disputed flag = Yes | Included in dispute count |
| UAT-07 | Segment filter applied | Totals match filtered rows |

Business owner validates KPI definitions; Finance validates receivables interpretation; IT/data owner validates source fields and refresh logic. Log defects with owner, severity, evidence and retest status.
