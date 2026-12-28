# Impact assessment: CV screener

> **Fictional company.** Isarwall Versicherung AG and Supplier A are invented by me for my portfolio project.
>
> **The test used a stand-in.** The pilot results come from a short script using Google's Gemini model, not from Supplier A's product or any real recruitment product.

**Status:** Stage 4, final. 28 December 2026.
**Covers:** a data protection impact assessment (DPIA) under GDPR Article 35, and a voluntary look at fundamental rights.
**Based on:** [AI inventory](02-ai-inventory.md), [risk classification](03-risk-classification.md) and [pilot results](05-bias-test-results.md).

## Decision

**Approve with conditions.** Isarwall may continue with the CV screener, but must not use it on real applicants until every condition in section 7 marked "before buying" or "before use" is met. This is my recommendation as AI governance officer. The management board makes the final decision.

## 1. Why this assessment is needed

- **DPIA:** GDPR Article 35 requires one when processing is likely to create a high risk for people. The screener scores applicants automatically, and the score can influence who gets a job interview. The German authorities' DPIA list also covers AI that evaluates personal aspects of people.
- **Fundamental rights:** AI Act Article 27 probably does not require this part, because Isarwall is a private insurer and this is a recruitment tool. I do it voluntarily because a biased score could affect about 2,400 applicants a year.

## 2. What the tool does

| | |
|---|---|
| **Purpose** | Score each CV from 0 to 100 against a job description, to help recruiters decide whom to look at first |
| **Status** | Proposed. Not bought and not in use |
| **Users** | 6 recruiters. Hiring managers see the shortlist |
| **People affected** | About 2,400 applicants a year |
| **Data** | CV text and job description. CVs can show name, gender, nationality, age and sometimes health or family details |
| **Supplier** | Supplier A, using a large language model made by another company |
| **Human role** | A recruiter sees the score and the CV and makes every decision. No automatic rejection |

## 3. Is it necessary and proportionate?

**The need is not yet proven.** Each recruiter handles about 400 applications a year, or roughly 8 a week on average. Applications may arrive in waves, so some weeks could be much busier. HR must show that the tool solves a real problem.

**A less intrusive option exists.** Recruiters could use a clear checklist for each job, without AI. HR should compare the tool with this option.

**The legal basis is open.** Isarwall must choose and document one before use. GDPR Article 6 is the starting point. After a ruling by the EU Court of Justice (Case C-34/21), relying only on section 26 of the German Federal Data Protection Act is risky.

## 4. What the pilot showed

The pilot used 2 made-up CVs and 64 scorings. **It is too small to show that the tool is biased or fair.**

- The same borderline CV scored 45 once and 60 the next time, with nothing changed.
- The borderline CV scored 75 twice with Turkish nationality, and 60 and 65 with German nationality. With two scorings each, this could be chance.
- The strong CV scored 95 every time.

A single score is therefore not reliable enough to decide who is invited, and the risk of bias remains open.

## 5. Rights that could be affected

| Right (EU Charter) | How the tool could affect it |
|---|---|
| Protection of personal data (Article 8) | CVs contain a lot of personal data, which also goes to a supplier |
| Right to engage in work (Article 15) | A wrong score could cost someone a job interview |
| Non-discrimination (Article 21) | Scores could differ by origin, sex, age, disability or other grounds |
| Equality between women and men (Article 23) | Scores could favour one gender |
| Effective remedy (Article 47) | Applicants cannot challenge a score they do not know about |

In Germany, the General Equal Treatment Act (AGG) also protects applicants from discrimination.

## 6. Risks and safeguards

The ratings are my judgement. "After" assumes that every condition in section 7 is met.

| Risk | Before | Main safeguards | After |
|---|---|---|---|
| **Discrimination** by gender, origin, age or another ground | High | Full bias test on Supplier A's product, regular checks | Medium |
| **Unstable scores:** the same CV gets different results | High | Test for stability, never use a fixed cut-off score | Medium |
| **Recruiters trust the score too much** and ignore low-scoring CVs | High | Read every CV before seeing its score, training | Low to medium |
| **Sensitive data** in CVs, such as health details, is processed | High | Ask applicants to leave it out, remove it before scoring | Medium |
| **Applicants do not know** that AI is used | High | Clear notice in the application form, contact person | Low |
| **Supplier misuses or loses data** | Medium | Data processing contract, no training on applicants' CVs | Low |

**What risk remains:** medium. Bias can be reduced but never fully ruled out. If the risk is still high after the safeguards, Isarwall must consult the data protection authority before use (GDPR Article 36).

## 7. Conditions

| No. | Condition | When | Owner |
|---|---|---|---|
| 1 | HR shows why the tool is needed and compares it with a checklist without AI | Before buying | Head of Human Resources |
| 2 | Supplier A provides its own bias test results, technical documents and its AI Act classification | Before buying | AI governance officer |
| 3 | A full bias test is done on Supplier A's actual product, not the stand-in. It covers more CVs and more grounds, such as age and disability | Before buying | AI governance officer |
| 4 | The contract covers data protection (GDPR Article 28), bans training on applicants' CVs and gives Isarwall the right to test | Before buying | Risk, Compliance and Legal |
| 5 | The data protection officer gives advice on this assessment (GDPR Article 35(2)) | Before use | Data protection officer |
| 6 | The works council is informed and involved | Before use | Head of Human Resources |
| 7 | Legal basis, storage period and deletion of CVs and scores are documented | Before use | Risk, Compliance and Legal |
| 8 | Applicants are told clearly that AI is used, and can ask for an explanation or a second review by a person | Before use | Head of Human Resources |
| 9 | Recruiters are trained and read every CV before they see its score | Before use, then always | Head of Human Resources |
| 10 | Logs are kept for at least six months, and scores are checked for bias every six months | During use | AI governance officer |

**How the bias test is judged.** The test fails if it finds a clear average difference of 3 points or more between groups. An unclear result also counts as not passed. The 3 points are my own limit, not a legal one.

**Stop rule.** Isarwall stops using the tool if a check shows a clear difference of 3 points or more, if recruiters skip the reading rule, or if Supplier A changes the model without telling Isarwall.

## 8. Human oversight

1. The recruiter reads the CV and notes a first opinion.
2. Only then does the recruiter see the score.
3. If the two differ strongly, a second recruiter looks at the CV.
4. A person makes and records every decision. No applicant is rejected because of a score alone.

This removes most of the time saving. The remaining benefit is a second opinion, and HR must decide in condition 1 whether that is worth it.

## 9. Reasons for the decision

I recommend approval with conditions, not plain approval. The pilot was too small to show that the tool is fair, and the same CV received different scores. Using it now could harm applicants and break equality law.

I do not recommend a final rejection, because the pilot did not prove bias either, and it tested a stand-in, not Supplier A's product. The open points can be checked before anyone is affected.

If any condition marked "before buying" or "before use" is not met, the answer becomes no.

**Next review:** when conditions 1 to 4 are complete, after any major change to the tool, and at least once a year during use.
