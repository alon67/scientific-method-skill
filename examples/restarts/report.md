# Do several short climbs beat one long climb?

Hill climbing on three bumpy test functions, 30 December 2026.

## Summary
With the same total number of evaluations, ten short climbs from random starts clearly beat one long climb on two of three test functions, but not on the third. By the rule fixed in advance the hypothesis is **undecided**: whether splitting helps depends on the function. It also depends on the size of the climber's steps. Before adopting it, try your own function with two or three step sizes.

## General goal
To minimise bumpy functions as well as possible with a simple hill climber and a fixed computing budget.

## The question and the hypothesis
**Question.** With the same total number of evaluations, do ten climbs from random starting points (keeping the best) end lower than one long climb?

**Hypothesis**, written before the experiment: yes, on bumpy functions. On each of the three functions the short climbs would end lower in at least 65 % of comparisons.

## Rationale
A climber that only accepts improvements cannot leave the dip it has reached. New starting points try other dips, but each climb then has only a tenth of the time. Theory alone does not say which effect wins, and the test takes seconds.

## The experiment
Each step adds a random displacement to the current point; the climber moves if the value is not higher. The step size stays fixed, at 2 % of the width of the search box in the main test. One climb of 20,000 evaluations was compared with ten climbs of 2,000.

The three standard test functions, each with five variables and a lowest value of 0, were Rastrigin (regular dips around one broad basin), Schwefel (deep dips far apart) and Ackley (many shallow dips in one funnel). Each method was repeated 200 times. The main measure was the share of all pairings of a short-climb repeat with a long-climb repeat that the short climbs won; 50 % means no difference.

The rule: **confirmed** if the share is at least 65 % on all three functions; **rejected** if it is 35 % or less on any, or below 65 % on all; **undecided** otherwise. Before the run, the program gave the same results as a plain one-point-at-a-time version, and on a smooth bowl both methods came close to zero.

## Results
In the main test the short climbs won 90 % of comparisons on Rastrigin and 91 % on Schwefel, but only 58 % on Ackley. Chance variation in these shares is about 3 percentage points.

| Function | Typical final value, one long climb | Typical final value, ten short climbs | Short climbs won |
|---|---|---|---|
| Rastrigin | 42 | 20 | 90 % |
| Schwefel | 970 | 541 | 91 % |
| Ackley | 2.10 | 1.98 | 58 % |

"Typical" is the median of 200 repeats; lower is better. Neither method came within 0.01 of the true minimum in any repeat.

The other step sizes were secondary tests and do not decide the verdict (Figure 1). With small steps the short climbs won on all three functions. With large steps they did not reach 65 % on any.

![Figure 1. The advantage of short climbs largely disappears when the steps are large. Each point compares 200 repeats of each method; steps are given as a share of the box width.](figure1.png){width=90%}

The total budget mattered for Ackley only. There the short climbs won 75 % of comparisons with 2,000 evaluations, 58 % with 20,000 and 42 % with 200,000. On the other two functions they won at least 87 % at all three budgets.

## Verdict and conclusions
**The hypothesis is undecided.** Two functions passed the 65 % mark and one did not, and none went clearly the other way. Splitting the budget can help a great deal, but it is not a safe rule for every bumpy function.

## Contribution to the general goal
Restarts are worth testing, but not worth adopting blindly. One observation, made after looking and therefore not yet tested: on Rastrigin and Schwefel, one long climb with large steps ended lower (typical values 6 and 391) than ten short climbs with the main step (20 and 541). For your goal, **the step size may matter more than restarts**.

## Limits
- These are three textbook functions with five variables; your function may behave differently.
- The program is a stand-in with a fixed step size. A climber that adapts its step could give another answer.
- Only ten climbs were tried against one.
- Step size and number of climbs were not tuned together.

## Recommendations
1. **Next experiment:** on your own function, compare one long and ten short climbs, each with its own best step size out of three or four. Choose the step sizes on separate trial runs.
2. **Cheaper alternative:** if the function is expensive, first compare step sizes with one long climb only.
3. **Your decision:** which function and budget to use. Both can change the answer.
