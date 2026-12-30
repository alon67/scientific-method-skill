---
name: scientific-method
description: Plans experiments and reports their results by the scientific method - general goal, specific question, working hypothesis, a series of small experiments with a decision rule fixed in advance, verdict (confirmed, rejected or undecided), contribution to the goal, conclusions and recommendations - and writes short plain-English PDF reports with few, simple figures. Use when the user wants to design, plan or approve an experiment, test, benchmark, comparison or simulation, find out why something fails, analyse or interpret finished runs, write a progress or experiment report, or decide what to do next in a research project. Applies to computational, laboratory and engineering experiments.
license: MIT
---

# Scientific method

Every experiment answers one question that serves the general goal, and every report shows the reader how.

**Goal → question → hypothesis → small experiment → result → verdict → contribution to the goal → next step**

## Principles

1. **Serve the goal.** Before proposing an experiment, name what each possible result would change. If nothing would change, do not run it.
2. **One small step at a time.** Prefer several small experiments with one question each to one large experiment with many.
3. **Decide before you look.** Hypothesis, main measure and decision rule are written down before the results exist.
4. **The user decides.** Present the design and wait for approval before anything costly, slow or irreversible.
5. **A rejected hypothesis is a result.** Report it as plainly as a success. "Undecided" is an honest verdict too.
6. **Claim only what was tested.** State the limits. One case is one case.
7. **Write to be understood.** Plain English, standard scientific terms, few and simple figures.

## Before you start

- Look for project notes: `.claude/scientific-method.local.md`, or a plan or experiment log named in the project's instructions. They hold the general goal, agreed terms, places for files and standing decisions. **They take precedence over this skill's defaults**, but only for work that belongs to that project. If the request is about something else, leave them aside and say so.
- Read what earlier experiments found. Do not repeat a settled question or build on a withdrawn result.
- If the general goal is written nowhere, state it in one sentence and ask the user to confirm it.

## Which step are you in?

| The user wants to | Do |
|---|---|
| attack a broad problem ("why does it fail?") | steps 1 and 2 |
| design or run one experiment | step 3, then 4 |
| analyse finished results | step 5 |
| have a report | step 6 |
| know what comes next | step 7 |

Match the effort to the cost. For a check of a few minutes, say the question, the expected result and what each outcome would mean in two or three sentences, then do it. Use the full design for anything that takes hours, money or material, or that will support an important claim. If the user asks for a design or a report of a cheap experiment, write it, but keep the design under a page and use the short report.

## Step 1. Frame the problem

Write three sentences and show them to the user:

- **General goal:** what the project wants to know or achieve.
- **Specific question:** the one thing to find out now. It can be answered by an observation.
- **Working hypothesis:** a definite answer that could turn out to be wrong, with the result it predicts.

If you cannot say which result would make you give up the hypothesis, rewrite it. If only one experiment is planned, show these sentences together with its design (step 3), so that the user is asked once.

## Step 2. Split the problem into small experiments

List the possible explanations, then order small experiments so that each one removes an explanation or decides whether the next is worth doing. Put cheap, decisive ones first. Copy [assets/programme.md](assets/programme.md) for the plan. Plan the first one or two in detail and the rest in one line each, because the results will change them.

## Step 3. Design one experiment

Read [references/design.md](references/design.md), then fill in [assets/experiment-design.md](assets/experiment-design.md). The design must have:

- the goal, the question, the hypothesis and its prediction;
- the rationale: why this experiment, and why now;
- what is compared, with exactly one difference between the things compared, and a control;
- one main measure, and other measures marked as secondary;
- a decision rule that covers **confirmed, rejected and undecided**, with the next step for each;
- how large luck can be, and how the design deals with it;
- settings that both sides share and that could reverse the result, and what is done about them;
- cost, a limit at which to stop, and the known limits of the experiment.

Give the user a short summary and the choices that are theirs. **Stop and wait for approval.** Record the approval and its date in the design.

## Step 4. Run it

- Check the instrument first: a small trial, a case with a known answer, and proof that a new tool gives the same result as the old one or as a simple independent version.
- Keep a dated log of starts, stops, faults and decisions, at the foot of the design or in the project's plan.
- Do not change the hypothesis, the measure or the rule while results come in. If something must change, write what, when, why and what was already known, and tell the user.
- An early look can stop a broken experiment. It cannot give the verdict, unless the design says so.

## Step 5. Judge the result

1. Check that the data are complete and the numbers come from the source, not from memory or an earlier text.
2. Apply the decision rule exactly as written and state the verdict. A narrow miss is a miss: report it as one. The user may still choose to go on; record that as their decision, not as a pass.
3. Look for other explanations: luck, unequal effort, a faulty tool, a lucky or unlucky case. Say which ones the experiment cannot rule out.
4. Report unexpected findings separately. They were not predicted, so they are new hypotheses and not conclusions.
5. If an earlier statement turns out to be wrong, correct it openly wherever it was made.

## Step 6. Report it

Read [references/reporting.md](references/reporting.md) and copy [assets/report.md](assets/report.md). After the title and a short summary, the order is always:

1. General goal
2. Specific question and working hypothesis
3. Rationale: the logic of this experiment
4. The experiment
5. Results
6. Verdict and conclusions
7. Contribution to the general goal
8. Limits
9. Recommendations

In a short report, neighbouring items may share a heading. None may be left out, and the order stays.

Build the PDF with `python <skill>/scripts/report_to_pdf.py report.md`, where `<skill>` is this skill's folder. Then **look at every page as an image** and correct what is wrong. A finished example, from design to PDF, is in [examples/restarts](examples/restarts).

In the chat give the verdict, what it means for the goal and the link to the PDF. Do not repeat the report.

## Step 7. Discuss the next step

Before moving on, ask with the user: **given this result, is the planned next experiment still the right one?** Give one recommendation with its reason, and the best alternative. Update the plan: what is done, what was learned, what remains. Then return to step 2 or 3.

## Common mistakes

- Running the experiment because it was next on the list, although the last result made it pointless.
- Changing several things at once and crediting one of them.
- Choosing the measure, the threshold or the best runs after seeing the results.
- Comparing arms that received different effort.
- Treating a difference between two single runs as an effect.
- Writing for insiders: code names, abbreviations, and references to earlier documents that the reader must remember.
