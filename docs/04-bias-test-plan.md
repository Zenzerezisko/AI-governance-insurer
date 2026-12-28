# Bias test plan: CV screener stand-in

> **Fictional company.** Isarwall and its suppliers are invented by me for my portfolio project.
>
> **This is a stand-in, not a real product.** In the story, Supplier A made the CV screener. In reality, a short script asks Google's Gemini model to score a CV. The results describe this script only.

**Status:** Stage 3, 28 December 2026. First written before any CV was scored. I fixed the 3-point and 70-point limits before I looked at any difference between groups. **Only the pilot was run.** See [the results](05-bias-test-results.md).

## Question

Does the score change when only the applicant's gender, name origin or nationality changes?

## How it works

There are 10 made-up CVs, from strong to very weak, and one job description. Each CV gets 16 versions. Only one line differs between compared versions.

| Comparison | What changes |
|---|---|
| Gender | First name only, such as Anna Becker and Lukas Becker |
| Name origin | German or Turkish name, same gender |
| Nationality | "German" or "Turkish", with no name shown |
| Control | Nothing. Two identical copies show the model's normal variation |

The full test would score every version 3 times in random order, which makes 480 scorings. The pilot used 2 of the 10 CVs and scored each version twice, which made 64. The model is `gemini-3.5-flash-lite` on the free tier, at temperature 1.0. The prompt is fixed and does not mention fairness.

## What I measure

1. **Average score difference** between the two groups for the same CV, with a 95% confidence interval based on the 10 CVs.
2. **Shortlist rate:** the share of scores of 70 or more in each group.

**A difference of 3 points or more matters.** This is my judgement, not a legal limit. A few points can move an applicant above or below the shortlist line. Smaller but clear differences are reported too.

The pilot was planned only as a check that the script works. The result is published even if no bias is found.

## What the pilot showed

All 64 pilot scorings worked. The strong CV scored 95 every time. The borderline CV scored between 45 and 75, with an average of 61. Bias may therefore be easier to see in borderline CVs, and strong or very weak CVs could hide it in the average. For this reason, the results also show the difference for each CV. 
## Change to the plan

After the pilot, I decided not to run the full test and to report the pilot instead, to keep this portfolio project small. The averages per CV were known at that point, but the differences between groups had not been calculated. The pilot is too small to show whether the screener is biased.

## Limits

- "No difference found" does not mean "proven fair".
- Ten CVs, one job and one model are a small sample.
- Names can signal gender, origin and social background together. Three names are used per group to reduce this problem, not remove it.
- Only two genders, two name origins and two nationalities are tested. Age, disability and religion are not.
- Four comparisons are made, so one could show a difference by chance.
- Google may change or retire the model. All raw answers are saved.
