# Healthcare referral context: a matched-policy case series

**Surolia Marketing · Bhagyashree Surolia · 2 January 2027**

A descriptive public-source case series, not a survey or ranking experiment. Three purposefully selected pairs of general and specialty appointment pages (Mayo Clinic, Cleveland Clinic, Stanford Health Care) demonstrate why the scope of a referral answer matters. A fourth organization, Johns Hopkins, provides an additional example of the difference between a referral and a physical referral letter. These sources are not client data.

- [Research article](index.html)
- [Source-coded CSV](referral-context.csv)
- [Reproduction script](build.py)
- [Denominator test](test.py)

Run from this directory with Python 3:

```sh
python3 build.py
python3 test.py
```

This regenerates the hand-coded public-source dataset and verifies the counts (3 matched pairs, 3 selected pairs with specialty prerequisites, 1 supplementary example, 7 source pages). It does not repeat the manual source reading, estimate population prevalence, test AI answers, or show that a search system uses a given patent. Read each source page again for a fresh replication.

The conceptual reference is [Google patent US11409748B1](https://patents.google.com/patent/US11409748B1/en), granted August 9, 2022. It describes possible adjustments to answer-passage scores using heading context. No claim of deployment is made. General policy and specific prerequisites are compatible, not evidence of erroneous websites.

Methodological corrections and replication questions: bhagyashree@suroliamarketing.com.
