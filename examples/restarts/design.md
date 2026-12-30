# Do several short climbs beat one long climb with the same budget?

30 December 2026. **Status: written before any run.** This is a worked example made to test the skill, so the approval step was only simulated. In a real project the user's approval and its date stand here.

## General goal
Minimise bumpy functions as well as possible with a simple hill climber and a fixed computing budget.

## Specific question and working hypothesis
**Question.** With the same total number of function evaluations, do 10 climbs from random starts (keeping the best) end lower than one long climb?

**Hypothesis.** Yes, on bumpy functions.

**Prediction.** On each of three bumpy test functions, the split search ends lower than the long climb in at least 65 % of comparisons. If wrong, the share is near 50 % or below.

## Rationale
A climber that only accepts improvements stays in the dip it has reached. New starts visit other dips, but each climb then has a tenth of the time. Which effect is larger can only be measured. The run takes seconds.

## The experiment
The climber adds a normal random step to the current point, keeps the point inside the box, and moves if the value is not higher. Step size is fixed. The climber is a stand-in for the user's own program.

| | control | test |
|---|---|---|
| number of climbs | 1 | 10 |
| evaluations per climb (starts included) | 20,000 | 2,000 |
| the same in both | total 20,000; step 2 % of the box width; start uniform in the box; 5 variables | |

Functions: Rastrigin (regular dips around one broad basin), Schwefel (deep dips far apart), Ackley (many shallow dips, one funnel).
200 independent repeats per arm and function. Random numbers are independent between arms (no pairing).

## What is measured
**Main measure.** Per function, the share of all (split, long) pairs of repeats in which the split search ends lower (ties count half).

**Secondary, not used for the verdict.** Median final value; how often each arm ends within 0.01 of the true minimum; the same comparison with step 0.5 % and 10 % of the width, and with total budgets 2,000 and 200,000.

## Decision rule, fixed now

| Result (share on the three functions) | Verdict | Next step |
|---|---|---|
| at least 65 % on all three | confirmed | split the budget; next find the best number of climbs |
| 35 % or less on any, or 65 % on none | rejected | do not split by default; look at step size |
| otherwise (65 % on some, none at 35 % or less) | undecided | it depends on the function; test on the user's own functions |

**Luck.** With 200 repeats per arm the share has a standard error of about 3 percentage points.

## Checks before the start
The array code must give the same end points as a plain one-point-at-a-time climber fed the same random numbers. On a smooth bowl both arms must reach nearly zero, the long climb no worse than the split.

## Cost and stopping limit
Under 2 minutes of one processor core. Stop at 3 minutes.

## Limits
Three textbook functions, one dimension count, one simple climber. Nothing here shows how the user's own functions behave. 10 climbs is one choice of many.

## Changes after approval
None.

## Log
- 30 December 2026 - checks passed: same end points as the plain climber on all three functions; both arms close to zero on the smooth bowl.
- 30 December 2026 - main run finished in 34 s on one processor core, without faults.
