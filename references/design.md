# Designing an experiment

## Contents
- The hypothesis
- Splitting a problem into small experiments
- What to compare
- Luck
- The main measure
- The decision rule
- Cost, pilot and limits
- After the start
- Checklist

## The hypothesis

A good working hypothesis is a definite statement that predicts something you can observe, with a direction and preferably a size.

| Weak | Better |
|---|---|
| The new method may help. | With equal computing time, the new method gives a lower error than the old one in most cases. |
| Temperature affects growth. | Plants at 25 °C are at least 10 % taller after two weeks than plants at 20 °C. |

Ask: *What result would make me give it up?* Then ask: *What else could produce the result I predict?* The second answer tells you which control you need.

## Splitting a problem into small experiments

A broad question ("why does it fail?") hides several smaller ones. Follow the chain of events and test each link separately.

Example, a search program that misses a known answer:

| Small question | If yes | If no |
|---|---|---|
| Does the known answer get the best score? | the search is at fault | the score is at fault: repair it first |
| Does the search ever propose the right answer? | look at how it judges proposals | look at how it makes proposals |
| Does it recognise a good proposal? | look at how it keeps good ones | improve the judging, then repeat the full test |

- Each experiment has one question, and each answer sends you somewhere.
- Do the cheap experiment that could end a line of work before the expensive one that assumes it.
- After the small tests, repeat the whole test. A part that improves alone may not improve the whole.

## What to compare

- **One difference.** The things compared are alike in all but one respect. If two changes make sense only together, test them together and say that their shares are unknown. If each is of interest alone, add an arm.
- **A control.** Usually the present method or no treatment. Useful extras:
  - *known answer:* a case where the truth is known, such as surrogate data made from a known model or a standard sample. It shows whether the method can succeed at all;
  - *sham:* the same handling without the active part, to show that the part matters and not the handling.
- **Equal effort.** Give both sides the same time, tuning, attempts and care. If the new method gets more, add a control that gets as much.
- **Shared settings.** Equal is not always fair. If a setting that both sides share could reverse the result, either tune it for each side with equal effort, or test several values under the rule, or say in the verdict that it holds only for this value.
- **Fair order.** Mix or alternate the order of the runs, so that drift, fatigue or a change of machine does not favour one side.
- **Old results as a control** are acceptable only if nothing else changed. Repeat one of them to check.

## Luck

- Repeat the *same* condition at least once. The spread between identical runs is the yardstick for every difference.
- Count independent repeats, not measurements. Ten readings of one sample are one sample.
- Paired comparisons remove shared variation only if the pairs truly share it. The same random seed, for example, may not keep two runs comparable once their paths part.
- With many repeats, use a measure of the whole group: the median difference with its spread, or the share of all pairings (one result from each side) that the new method wins, where 50 % means no difference.
- Say how often luck alone would pass the rule. Lower in all three of three pairs happens by luck once in eight.
- When repeats are cheap, add repeats before adding conditions. For formal sample sizes use a power calculation.

## The main measure

- Choose **one**, and define it so that somebody else would get the same number. All others are secondary and cannot give the verdict.
- Put it on a scale with a meaning: relative to noise, to the best possible, or to the control.
- Avoid a measure that the change improves by construction. If a step shortens the last stage, measure the end of the whole process.

## The decision rule

Write it as a table before the start. Every possible result falls in one row.

| Result | Verdict | Next step |
|---|---|---|
| better in all repeats, and by at least the smallest useful amount | confirmed | adopt it; test it on a second case |
| better in most repeats, or by less | undecided | a fixed number of extra repeats, then the final rule |
| otherwise | rejected | what this rules out, and where to look instead |

- Fix the smallest difference that would matter in practice, not only one that is detectable.
- If the hypothesis covers several cases (materials, data sets, functions), say how many must pass, and what one clear result in the opposite direction means.
- Two hypotheses need two rules.
- Do not add repeats until the result looks right. Fix the number, and what happens after "undecided".

## Cost, pilot and limits

- Give the time, material or money of the whole experiment and of its first part. Name a limit at which it stops and is discussed.
- A small pilot may set the amounts (how long, how many, how large). Its data do not count in the verdict, unless the design says so.
- List what the experiment cannot show, even if it succeeds.

## After the start

Record every departure from the design: what, when, why, and whether results were already visible. If a rule was a mistake, say so, report the verdict by the old rule and by the new one, and let the user decide which to use.

## Checklist

- [ ] The question serves the general goal, and each result changes what is done next.
- [ ] The hypothesis can be wrong.
- [ ] One difference between the arms; a control; equal effort.
- [ ] No shared setting could reverse the result unnoticed.
- [ ] One main measure that the change does not improve by construction.
- [ ] The rule covers confirmed, undecided and rejected, also when the cases disagree.
- [ ] The size of luck is known, or the design measures it.
- [ ] Cost, stopping limit and limits of the conclusions are stated.
- [ ] The user approved it, with the date.
