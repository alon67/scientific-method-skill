# Reporting an experiment

## Contents
- Choose the length
- What each section does
- Writing
- Figures and tables
- The PDF
- Checks before handing over

## Choose the length

| Kind | Use | Form |
|---|---|---|
| Short | one small experiment | 1 page of continuous prose, usually without figures |
| Standard | one experiment or stage | 2-3 pages, at most 2 figures |
| Overview | a series of experiments | an overview table (hypothesis, main result, verdict), then a short part per experiment, then common conclusions |

Use the standard form for anything larger than a small experiment, unless the user asks otherwise. If a series is still running, ask whether to report now or wait and report everything together.

## What each section does

- **Title:** the question in plain words.
- **Summary** (standard and overview): what was asked, what was found, the verdict and what follows. A reader who stops here has the message.
- **General goal:** one or two sentences, so that the report can be read alone in a year.
- **Question and hypothesis:** the specific question, then the working hypothesis as it was written before the experiment.
- **Rationale:** the logic. Why does this experiment answer the question, and why now?
- **The experiment:** what was compared, how often, what was measured and the rule fixed in advance. Enough to judge it, not to repeat it. Point to the design for details.
- **Results:** the main measure first, then what explains it. Facts only.
- **Verdict and conclusions:** say *confirmed*, *rejected* or *undecided*, by the rule. "Confirmed" means that it passed this test under these conditions; it is not proof. Then say what may be concluded.
- **Contribution to the general goal:** what we know now that we did not know before, and what it opens or closes.
- **Limits:** what could still be wrong, and what was not tested.
- **Recommendations:** the next step with its reason. Mark decisions that belong to the user.

In the short form the same order holds, as flowing paragraphs under four or five headings, for example: *Goal and question*, *The experiment*, *Result and verdict*, *What it means*, *Limits and next step*. Leave out the separate summary.

State the verdict in full once. The summary gives it in one sentence, and the contribution explains what it changes. Do not repeat it elsewhere.

## Writing

Write for an intelligent reader who knows the field but does not remember your files, run names or code.

- Short sentences, common words, active voice. One idea per sentence.
- Keep the **standard scientific terms** of the field, and explain a rare one once. Simple English does not mean inventing new names: "surrogate data" is better than "recordings with a hidden answer".
- Use one name for one thing throughout the report.
- No abbreviations, code names, setting names or run numbers in the text, unless the reader uses them daily.
- Do not refer to earlier work by number only. Say in half a sentence what it found.
- Give a number together with its meaning: "1,099, about twice the noise level".
- Round numbers. Give the count with a percentage when it is small: "7 of 10".
- Prefer connected prose in explanations. Use a list or table only for things that are really lists or tables.
- Do not state who the report is for, and do not praise the work.
- Separate what was measured, what you conclude and what you suspect.

| Instead of | Write |
|---|---|
| Arm B (cfg_v3, s11-13) yields sig. lower obj. | In all three repeats the new method ended with a lower error. |
| The results are very promising. | The error fell by 12 %, but in only two of three repeats. |
| As shown in E4, the operator is suboptimal. | An earlier test showed that the program spoils most new models while making them. |

## Figures and tables

- Add a figure only if it carries an essential message that words cannot carry as well. One or two are usually enough.
- One message per figure, stated in the caption's first sentence.
- Few lines, large labels, direct labels in place of a legend where possible, units on the axes, axes from zero for bars, and a reference line for "no effect", "noise" or "best possible".
- Show single repeats as points if there are few. If there are many, show the median with the range of the middle half, or the whole distribution.
- It must work in **black and white**: tell things apart by grey level, line style and marker shape.
- No decoration, three-dimensional effects, double axes or dense panels.
- `assets/plain.mplstyle` gives matplotlib this look: `plt.style.use("<skill>/assets/plain.mplstyle")`.
- A table has few columns and short cells. Put the most important comparison side by side.

## The PDF

```bash
pip install reportlab                      # once
python <skill>/scripts/report_to_pdf.py report.md [-o report.pdf] [--paper A4|letter]
pdftoppm -png -r 70 report.pdf page        # pages as images, to look at them (from poppler)
```

The script and the figures may need different Python installations: one with `reportlab`, one with `matplotlib`.

The script reads simple Markdown: headings, paragraphs, **bold**, *italic*, `code`, lists, tables and images on their own line. `![Figure 1. Caption.](figure.png){width=80%}` sets a caption and a width. If the project has its own report format or tool, use that.

Keep the Markdown and the figure script beside the PDF, so that the report can be corrected.

## Checks before handing over

- [ ] Every number was compared with its source file.
- [ ] The verdict follows the rule as it was written before the experiment.
- [ ] Results against the hypothesis are as visible as those for it.
- [ ] Somebody who has not seen the project's files could follow every sentence.
- [ ] Every page was viewed as an image: no cut table, lonely heading, tiny label or empty half page.
- [ ] Figures are readable in black and white.
