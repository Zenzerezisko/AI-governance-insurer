# Company rules for using AI

> **Fictional company.** Isarwall Versicherung AG and its suppliers are invented by me for my portfolio project. These are short sample rules, not legal advice.

**Status:** Stage 5, final. 28 December 2026.
**Based on:** [risk classification](03-risk-classification.md) and [impact assessment](06-impact-assessment-cv-screener.md).

## 1. AI use policy for staff

**Applies to:** all staff, for every AI tool used at work.

**You may**
- Use approved AI tools to draft, shorten and translate text.
- Enter your own basic work details, such as name, job title and work email.

**You must**
- Remove details that identify anyone else before you enter text.
- Read and correct every AI text before you send it. You are responsible for it.
- Complete the AI training for the tools you use.
- Report problems straight away (see section 4).

**You must never**
- Enter health data about anyone, including yourself.
- Use the writing assistant to compare, score or select applicants, or to evaluate staff.
- Let an AI score alone decide about a person.
- Use an AI tool for work that Isarwall has not approved.

**Extra rules for each system**

| System | Rule |
|---|---|
| CV screener | Not allowed until all conditions in the impact assessment are met. After that, read the CV before you see the score |
| Fraud detector | A specialist decides on a flagged claim within 5 working days, or a manager approves more time. Tell the customer that an extra check is needed, without accusing them |
| Chatbot | Show a clear message that it is an AI before the first answer. Always offer a person |
| Writing assistant | Remove personal details of others. No health data |

## 2. Approval workflow

| Step | What happens | Who |
|---|---|---|
| 1. Request | The team describes the tool, its purpose and its data | System owner |
| 2. Classify | Check the AI Act category and give an internal impact rating | AI governance officer |
| 3. Check | Supplier questionnaire, data protection, IT security and, where needed, the works council | Risk, Compliance and Legal, with IT and Data |
| 4. Assess | DPIA and bias test for high-risk or high-impact systems | AI governance officer. The data protection officer advises |
| 5. Decide | High-risk or high-impact: management board. Others: Chief Risk Officer | As listed |
| 6. Review | Once a year, and after any major change, incident or change in the law | System owner and AI governance officer |

No tool goes live before step 5 is complete. Every decision is recorded in the AI inventory.

## 3. Supplier questionnaire

**The system**
1. What is the system meant to be used for, and what should it not be used for?
2. Which AI model does it use, and who made that model?
3. How do you classify it under the EU AI Act, and why?

**Data**

4. Which personal data do you process, where, and for how long?
5. Do you or others train models on our data? Can this be switched off?
6. Which other companies receive our data?

**Fairness and quality**

7. How did you test for bias, on which groups, and what were the results?
8. How accurate and how stable are the results? Does the same input give the same result?
9. May we test the system ourselves?

**Control**

10. Can a person check, change and override each result?
11. What logs are kept, and can we access them for at least six months?
12. How will you tell us about model changes, errors and security incidents, and how quickly?
13. How can we leave the contract and get our data back?

**Red flags:** no bias results, no right to test, training on our data, or unannounced model changes.

## 4. Incident plan

**An AI incident is**, for example, a biased result, a wrong chatbot answer that harms a customer, personal data entered by mistake, or a system that fails.

| Step | When | What | Who |
|---|---|---|---|
| 1. Report | Straight away | Tell the system owner and the AI governance officer | Anyone |
| 2. Stop the harm | Same day | Pause the system if people could be harmed. Switch to manual work. Keep the logs | System owner, with IT and Data |
| 3. Check legal duties | Same day | See the list below | Risk, Compliance and Legal, with the data protection officer |
| 4. Put it right | As soon as possible | Correct decisions, and inform the people affected | System owner |
| 5. Learn | Within 30 days | Find the cause, fix it and update the rules | AI governance officer |

The "same day" and "30 days" limits are company rules.

**Legal duties to check**
- **Personal data breach:** tell the data protection authority within 72 hours where feasible, unless a risk to people is unlikely (GDPR Article 33).
- **Serious incident with a high-risk system:** tell the supplier first, then the authority (AI Act Article 26(5), once it applies).
- **IT incident:** check whether it is a major one that must be reported under DORA Article 19.

**Example:** a recruiter notices that one group of applicants often gets lower scores. The tool is paused the same day, recruiters read all affected CVs again, and the tool stays off until a new bias test is passed.

## 5. How this maps to the NIST AI RMF

The NIST AI Risk Management Framework is voluntary. It has four functions. This table shows where our controls fit. It does not claim certification or compliance with any standard.

| Function | In simple words | Our controls |
|---|---|---|
| **Govern** | Set rules and responsibilities | Staff policy, approval workflow, AI governance officer, board decision |
| **Map** | Know what we use and whom it affects | Company profile, AI inventory, risk classification |
| **Measure** | Test and check | Bias test plan and pilot, stability check, supplier questionnaire |
| **Manage** | Act on the risks | Conditions in the impact assessment, stop rule, incident plan, yearly review |
