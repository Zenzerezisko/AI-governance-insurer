# AI inventory: Isarwall Versicherung AG

> **Fictional company.** Isarwall, its suppliers and all facts below are invented by me for my portfolio project.

**Status:** Stage 1, final. 27 December 2026.
**Kept by:** AI governance officer. Company facts come from [01-company-profile.md](01-company-profile.md).

## The four systems

| | AI-01 CV screener | AI-02 Claims fraud detector | AI-03 Customer chatbot | AI-04 Internal writing assistant |
|---|---|---|---|---|
| **Owner** | Head of Human Resources | Head of Claims | Head of Customer Service | Head of IT and Data |
| **Purpose** | Scores each CV from 0 to 100 against a job description, to help recruiters decide whom to look at first | Gives each new claim a fraud risk score and flags unusual claims for a closer check | Answers common questions about products, documents and claim status on the website | Helps staff draft, shorten and translate emails, letters and internal texts |
| **Users** | 6 recruiters in Human Resources. Hiring managers see the shortlist | 12 fraud specialists in Claims. Claims handlers see the flag | Customers and website visitors. Customer Service staff take over chats | About 400 office staff across all teams |
| **People affected** | Job applicants, about 2,400 per year | Customers who make a claim, and other people named in it, such as witnesses or injured third parties | Customers and website visitors | Staff who use it, and anyone whose details are typed into it or who receives the text |
| **Data used** | CV text and job description. CVs can show name, gender, nationality, age and sometimes health or family details | Claim details, policy and claims history, payment data, repair invoices. Motor claims can include injury details | Chat text, and policy number and claim status after the customer identifies themselves. Customers may type in sensitive details | Whatever staff type or paste in. Customer and health data are not meant to be entered, but there is no written rule yet |
| **Supplier** | Supplier A, a recruitment software company. Uses a large language model made by another company | Supplier B, a fraud analytics company. The model was adjusted using Isarwall's past claims | Supplier C, a chatbot company. Uses a large language model made by another company | Supplier D, a large software company. Standard product, not adjusted for Isarwall |
| **Human involvement** | Planned: a recruiter sees the score and the CV, and makes every decision to invite or reject. No automatic rejection. Risk: recruiters may not open low-scoring CVs | A fraud specialist reviews every flagged claim. The system cannot reject a claim, but a flag delays payment | No human checks answers before they are sent. A customer can ask for a person at any time. The chatbot cannot decide claims or change policies | The staff member reads, edits and sends the text. Nothing is sent automatically |
| **Status** | **Proposed.** Supplier's offer received, not bought and not in use | **In use** since March 2024. Covers motor, household and building claims | **Pilot** since September 2026, on the household insurance pages only | **In use** since January 2026 |
| **Review in this project** | On paper **and** tested for bias | On paper only | On paper only | On paper only |

## What is real and what is not

- In the story, Supplier A made the CV screener. In reality, this project tests a small stand-in: a script that asks an existing AI model to score a CV against a job description. The results will describe that stand-in, not a real recruitment product.
- The other three systems do not exist and will not be built or tested.
- The suppliers are called A to D so that no real company is suggested.

## Keeping this up to date

These facts are the reference for every later document. If one changes, change it here first, then in the documents that use it. AI Act categories and provider or deployer roles are left out on purpose, because they belong to Stage 2.
