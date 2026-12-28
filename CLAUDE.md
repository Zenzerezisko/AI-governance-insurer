# AI Governance Programme for a Fictional Munich Insurer

## What this project is
A portfolio project by RJ Kesav Chandar (MSc Data and Society, TUM) for working student roles in AI governance, compliance and risk.

RJ acts as AI governance officer for a fictional, mid-sized insurer in Munich. The insurer uses, or wants to buy, four AI systems. RJ reviews all four, tests one, recommends whether it should be used, and writes the rules for using AI safely.

| System | What happens to it |
|---|---|
| CV screener | Reviewed on paper AND tested for bias |
| Claims fraud detector | Reviewed on paper only |
| Customer chatbot | Reviewed on paper only |
| Internal writing assistant | Reviewed on paper only |

In the story, a supplier made the CV screener. In reality, we build a small stand-in: a script that asks an existing AI model to score a CV against a job description. The report must say this openly.

## Rules for Claude
1. Stay in scope. Build only what is listed here. If something else seems useful, suggest it in one line and wait.
2. Work one stage at a time. Stop at the end of each stage, show the result and wait for RJ's approval.
3. RJ writes the legal reasoning and the final decision. Give him the structure, the questions and the relevant articles. Mark gaps as `[RJ: ...]`. Do not fill them in unless he asks. You may review and challenge his drafts.
4. Never invent results, sources or legal text. Mark anything unchecked as `[VERIFY]`.
5. Use only made-up CVs. No real applicants, and no real people's details.
6. Keep API keys in `.env` and out of Git. Show the number of calls and estimated cost, and get RJ's yes, before any paid run.
7. Do not publish, push or deploy without asking.
8. Write in clear, simple English. No German deliverables. Explain German legal terms in English.
9. Label the company as fictional in every document. Do not use a real insurer's name or logo.
10. Do not build a web app, a login, a chatbot, a fraud detector or a general AI Act checker.

## Stages

### 1. Company and AI inventory
- One-page company profile: fictional name, size, types of insurance sold, teams. State whether it sells life or health insurance, because this affects the legal analysis.
- One table covering all four systems: owner, purpose, users, people affected, data used, supplier, human involvement, status.
- These facts are invented, so keep them consistent across every document.

### 2. Risk classification
For each system: AI Act category, provider and deployer, reasoning, relevant articles, open questions, confidence.

### 3. CV screener and bias test
- Python. A small screener with one fixed prompt and a structured score from 0 to 100.
- Start with one job description and about 10 base CVs of varied quality.
- Make copies of each CV that change ONE signal only: gender, name origin or stated nationality. Everything else stays identical.
- Names can signal both gender and origin, so use several names per group and note this limit.
- Score every version several times, in random order. Include identical copies as a control, to measure the model's normal variation.
- Before the main run, write down the measures and what size of difference would matter.
- Report the average paired score difference with a confidence interval, and the shortlist rate per group.
- Log the model name and version, date, settings, prompt and raw outputs.
- Do a small pilot first. Publish the result even if no bias is found. "No difference found" does not mean "proven fair".

### 4. Impact assessment for the CV screener
- One document covering a GDPR Article 35 DPIA and fundamental rights, using the test results.
- Include: purpose, necessity, data, people affected, risks, safeguards, remaining risk, human oversight.
- End with ONE decision: approve, approve with conditions, or reject.

### 5. Rules for the company
- AI use policy for staff: 2 to 3 pages
- Approval workflow: who reviews, who signs off, when it is reassessed
- Supplier questionnaire: 1 to 2 pages
- Incident plan: 1 to 2 pages
- One table mapping the controls to the NIST AI RMF (Govern, Map, Measure, Manage)

### 6. Final report
- One-page summary for the board: findings, decision, conditions. This is what recruiters will read.
- README: what it is, main result, how to run the test, limits.
- A simple portfolio page comes last, and only if RJ asks.

## Legal starting points
Checked on 25 December 2026, partly through secondary sources. RJ must check each one against the official text before publishing.

- CV screener: Annex III point 4(a) of the AI Act lists recruitment AI, including tools that filter applications and evaluate candidates.
- High-risk rules for Annex III systems apply from 2 December 2027 (Regulation (EU) 2026/1744 moved the date from 2 August 2026).
- The Commission's guidelines on high-risk classification were published as a draft on 19 May 2026. Check whether the final version is out.
- Company duties for high-risk systems are in Article 26: human oversight, monitoring, logs for at least six months, informing workers and affected people.
- Fundamental rights assessment, Article 27: covers public bodies, private providers of public services, and credit scoring or life and health insurance pricing. A private insurer's CV screener is probably outside it, so treat ours as voluntary and explain why.
- Fraud detector: claims fraud detection does not appear in the Annex III points we checked (4 and 5). Check the full list. EIOPA's opinion on AI governance (EIOPA-BoS-25-360, 6 August 2025) is relevant. Its possible harm to customers may be greater than its legal category suggests.
- Chatbot: check the transparency duties in Article 50.
- Writing assistant: usually low risk. The main concern is staff pasting in customer or health data.
- GDPR: check Articles 5, 6, 9, 13, 14, 22, 28 and 35.
- Germany: check works council rights, including section 95(2a) of the Works Constitution Act (BetrVG).
- DORA: check where it applies to AI suppliers and incidents.
- ISO/IEC 42001 is a paid standard. Use the NIST AI RMF as the main framework and never claim ISO compliance.

Official sources:
- AI Act: https://ai-act-service-desk.ec.europa.eu/en/ai-act/annex-3 , /article-26 , /article-27
- NIST and ISO comparison: https://airc.nist.gov/docs/NIST_AI_RMF_to_ISO_IEC_42001_Crosswalk.pdf
- EIOPA opinion: https://www.eiopa.europa.eu/document/download/88342342-a17f-4f88-842f-bf62c93012d6_en

## Folder structure
```
docs/    numbered documents, one per deliverable
test/    screener, CV data, test script, results
README.md
.env     never committed
```

## Finished when
- All four systems are classified, with RJ's own reasoning
- The bias test can be rerun from the README
- The impact assessment uses the real test results and ends in a decision
- The short documents agree with the inventory
- No `[RJ: ...]` or `[VERIFY]` marks remain
