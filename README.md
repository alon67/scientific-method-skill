# scientific-method

An agent skill for planning experiments and reporting them by the scientific method.

**Goal → question → hypothesis → small experiment → result → verdict → contribution to the goal → next step**

It helps an AI assistant, and the person who works with it, to

- turn a broad problem into a series of small experiments with one question each;
- write a short design with a control, one main measure and a decision rule fixed in advance, and wait for approval;
- judge the result by that rule: confirmed, rejected or undecided;
- write a one- to three-page report in plain English, with few and simple figures, as a PDF that prints well in black and white;
- ask after every result whether the planned next experiment is still the right one.

It is not tied to a field. It has been used for computational experiments, and the rules apply to laboratory and engineering work as well.

## Install

For all your projects:

```bash
git clone https://github.com/alon67/scientific-method-skill ~/.claude/skills/scientific-method
```

For one project, put the folder in `<project>/.claude/skills/scientific-method` instead. The folder must be called `scientific-method`. It follows the open [Agent Skills](https://agentskills.io) format, so other agents that support the format can use it too.

The PDF script needs Python 3.8 or later and `pip install reportlab`. Figures are usually made with matplotlib.

## Use

Ask in your own words, for example:

- "Our new method sometimes fails. Plan small experiments to find out why."
- "Design an experiment that tells us whether the cheaper material is good enough."
- "The runs are finished. Judge the result and write the report."

## Your own project notes

Put the general goal, agreed terms, file locations and standing decisions of your project in `<project>/.claude/scientific-method.local.md`. The skill reads this file first, and it takes precedence over the defaults. The skill folder itself stays general.

## Contents

| File | Purpose |
|---|---|
| `SKILL.md` | the method, step by step |
| `references/design.md` | how to design an experiment, with a checklist |
| `references/reporting.md` | how to write the report, with a checklist |
| `assets/` | templates for the plan, the design and the report; a matplotlib style |
| `scripts/report_to_pdf.py` | simple Markdown to PDF |
| `examples/restarts/` | a small complete example that runs in under a minute: design, scripts, results, report and PDF |

## Limits

The skill gives structure, not statistical expertise. For sample sizes, complex designs, or studies with people or animals, use the proper statistical, ethical and registration procedures of your field.

## Related skills

These cover neighbouring ground and were read while writing this one. No text was copied from them.

- [experimental-design and hypothesis-generation](https://github.com/k-dense-ai/scientific-agent-skills) (K-Dense): statistical designs, randomisation, forming hypotheses
- [preregister](https://github.com/pedrohcgs/claude-code-my-workflow): formal preregistration documents
- [experimental-planner](https://github.com/dangeles/claude): laboratory protocols and resources
- [experiment-design](https://github.com/lingzhi227/agent-research-skills): staged experiments for machine-learning papers

## Licence

MIT, see [LICENSE](LICENSE).
