# Risk classification: Isarwall Versicherung AG

> **Fictional company.** Isarwall, its suppliers and all facts about them are invented by me for my portfolio project. The laws and official sources are real.

**Status:** Stage 2, final. 28 December 2026.
**Facts come from:** [01-company-profile.md](01-company-profile.md) and [02-ai-inventory.md](02-ai-inventory.md).

## How to read this document

Each system has the same six parts: AI Act category, provider and deployer, reasoning, relevant articles, open questions and confidence.

- "What the sources say" gives legal text and guidance only. It does not decide the category.

**Categories.** A system can fall under more than one, because the transparency duties apply on top of the high-risk rules (Article 50(6)).

| Category | Where it comes from |
|---|---|
| Prohibited | Article 5 |
| High-risk | Article 6, with Annex I or Annex III |
| Transparency duties | Article 50 |
| None of these | Staff AI literacy (Article 4) and other laws, such as the GDPR, still apply |

**Confidence scale.** High: the legal text answers the question directly. Medium: it depends on interpretation or draft guidance. Low: important facts or law are missing.

## Points that affect more than one system

**Dates.** Regulation (EU) 2026/1744 changed the AI Act's timetable.

| Rule | Applies from |
|---|---|
| Prohibited practices (Article 5) and AI literacy (Article 4) | 2 February 2025. Article 4 was reworded in July 2026. Some new prohibitions apply from 2 December 2026 |
| Transparency duties (Article 50) | 2 August 2026. Providers of systems already on the market before then had until 2 December 2026 to meet Article 50(2) |
| High-risk rules for Annex III systems (Chapter III, Sections 1 to 3) | 2 December 2027 |

**Systems already in use.** Under Article 111(2), the Act applies to operators of high-risk systems placed on the market or put into service before the high-risk rules start only if the design changes significantly after that date. Article 5 still applies.

**Commission guidelines.** The guidelines on high-risk classification were still labelled "draft" on the Commission's website on 27 December 2026, and no final version was found. They are quoted below as draft guidance, not as law.

**Personal accident insurance.** Isarwall sells no life or health insurance, but it does sell personal accident insurance. Paragraph 316 of the draft guidelines says accident risks should be considered covered by "health insurance" in Annex III point 5(c). That point covers risk assessment and pricing of individuals. According to the inventory, none of the four systems does this. It would matter if Isarwall later used AI to price accident insurance, because Article 27 would then be relevant too.

I accept the draft guidelines' reading as a cautious working position, because the guidelines are not final and not binding. It does not change the category of any of the four systems, because none of them assesses risk or sets prices for accident insurance. If Isarwall ever plans to use AI for that, it should treat the system as possibly high-risk and check Articles 6 and 27 before buying.

**Laws that apply to all four systems**

- **AI Act Article 4:** providers and deployers must take measures to support staff AI literacy.
- **DORA** (the EU regulation on digital resilience in finance): insurers are covered by Article 2(1)(n). Relevant parts are Article 28 (supplier risk and a register of contracts), Article 30 (contract terms), and Articles 17 and 19 (incidents). Article 2(3)(b) excludes some insurers by reference to Article 4 of the Solvency II Directive. This exclusion is for very small insurers and does not cover Isarwall.
- **GDPR Article 28:** a contract is needed where a supplier processes personal data on Isarwall's behalf.

---

## AI-01 CV screener

**Key facts:** Proposed, not bought. Scores CVs from 0 to 100 against a job description. A recruiter makes every decision, but may not open low-scoring CVs. Supplier A's product uses another company's large language model.

### AI Act category

High-risk, under Article 6(2) and Annex III point 4(a).

### Provider and deployer

Supplier A is the provider, because it offers the product under its own name. Isarwall would be the deployer, because its recruiters would use the system under its authority. The language model company is the provider of the underlying model, not of the screener. Isarwall could become the provider if it put its own name on the product or changed it substantially (Article 25(1)).

### Reasoning

**What the sources say**
- **Annex III point 4(a)** lists AI intended for recruitment or selection, "in particular to place targeted job advertisements, to analyse and filter job applications, and to evaluate candidates".
- **Article 6(3)** allows an exception where a listed system poses no significant risk, including by not materially influencing decisions. It gives four conditions, such as a narrow procedural task or a preparatory task. The exception is never available if the system profiles people.
- **GDPR Article 4(4)** defines profiling. The AI Act uses the same definition. It includes evaluating or predicting a person's performance at work.
- **Draft guidelines, paragraph 254:** an evaluation does not have to decide the outcome directly. It is enough that it "appreciably influences the decision-making process", for example through scores.
- **Draft guidelines, first example under point 4(a):** a tool that scores CVs against job descriptions is high-risk even though recruiters can override it.

**Assessment**

The screener scores applicants against a job description. This matches the words "to analyse and filter job applications, and to evaluate candidates" in Annex III point 4(a).

I considered the exception in Article 6(3). I do not think it applies. The tool evaluates how well a person fits a job, which is likely to be profiling, and profiling rules out the exception. A score is also more than a narrow procedural task.

A recruiter makes every decision, but this does not change the category. Recruiters are likely to read the higher-scoring CVs first and may never open the lower ones. The score can therefore influence who is invited.

The main risk is discrimination. CVs can show gender, nationality and age, and names can suggest gender or origin. The AGG protects applicants from discrimination on grounds such as sex, ethnic origin and age. I do not know whether the scores are biased, so Stage 3 tests a stand-in.

I also question whether the tool is needed. Isarwall receives about 2,400 applications a year and has 6 recruiters. That is about 400 each per year, or roughly 8 a week on average, although applications may arrive in waves. Stage 4 must examine this. If the tool is used, I recommend that recruiters read every CV before they see its score.

Article 27 probably does not require a fundamental rights assessment. Isarwall is a private insurer, I do not consider it a private provider of public services, and this system is not under Annex III point 5(b) or 5(c). I recommend a voluntary assessment, because a biased score could affect many applicants.

### Relevant articles

| Article | Why it matters here |
|---|---|
| AI Act 6 and Annex III 4(a) | Classification |
| AI Act 26 | Deployer duties: human oversight (2), input data (4), monitoring (5), logs for at least six months (6), telling worker representatives and affected workers (7), telling affected people (11) |
| AI Act 27 | Whether a fundamental rights assessment is required |
| AI Act 86 | Right to an explanation of certain decisions based on a high-risk system |
| GDPR 5 and 6 | Principles, and the legal basis for scoring applicants |
| GDPR 9 | CVs can reveal health or ethnic origin |
| GDPR 13 and 14 | What applicants must be told |
| GDPR 22 | Decisions based solely on automated processing |
| GDPR 35 | Data protection impact assessment, done in Stage 4 |
| German Federal Data Protection Act (BDSG) 26 | Employee data. Applicants count as employees under this section |
| German General Equal Treatment Act (AGG) 1, 6 and 7 | Bans discrimination on grounds such as ethnic origin, sex and age. Applicants are protected |
| Works Constitution Act (BetrVG) 95 | Selection guidelines need the works council's consent. In sites with more than 500 employees, the council can demand such guidelines. Isarwall has 640 in one office. Section 95(2a) says this also applies when AI is used in drawing up the guidelines |
| BetrVG 87(1) no. 6 | Co-determination on technical systems designed to monitor staff behaviour or performance |

### Open questions

- **Court ruling on scores:** in SCHUFA (Case C-634/21), the EU Court of Justice held that producing a credit score is itself an automated decision under GDPR Article 22(1) if a third party "draws strongly" on it. Could the same reasoning reach a CV score if recruiters rely on it heavily?
- **Works council:** section 95(2a) speaks of AI used when *drawing up* selection guidelines. Does a scoring tool that *applies* criteria fall under section 95 at all?
- **Legal basis:** after the EU Court of Justice's ruling in Case C-34/21, relying on section 26(1) BDSG alone is risky. Which basis in GDPR Article 6 should Isarwall document instead or as well?
- **Timing:** if Isarwall starts using the system before 2 December 2027, what does Article 111(2) mean for its duties? Should it meet Article 26 anyway?
- **Supplier A:** has it classified the product itself, and what documents can it provide?

### Confidence

High. The intended purpose matches the wording of Annex III directly, and the draft guidelines give a very similar example. The remaining doubt is that the guidelines are not final.

---

## AI-02 Claims fraud detector

**Key facts:** In use since March 2024 for motor, household and building claims. Gives each new claim a fraud risk score. A specialist reviews every flagged claim. The system cannot reject a claim, but a flag delays payment. Supplier B adjusted the model using Isarwall's past claims.

### AI Act category

Not high-risk and not prohibited, based on the facts in the inventory.

Isarwall internal rating: **high impact**, because a flag can delay an honest customer's payment. This rating is a company choice, not a legal category. It means stricter controls than the AI Act requires, such as human review, logs, error checks and a deadline.

### Provider and deployer

Supplier B is the provider, assuming it supplies the system under its own name. Isarwall is the deployer, because its fraud specialists use the system under its authority. Adjusting the model with Isarwall's claims data does not trigger Article 25(1)(a) or (b), because those rules apply to high-risk systems.

### Reasoning

**What the sources say**
- **Annex III, full list checked:** insurance claims fraud detection is not named in any of the eight areas. Point 5(b) covers creditworthiness and excludes systems that detect financial fraud. Point 5(c) covers risk assessment and pricing in life and health insurance.
- **Recital 58** says AI systems "provided for by Union law for the purpose of detecting fraud in the offering of financial services" should not be considered high-risk.
- **Draft guidelines, paragraph 314:** car and home insurance are not covered by point 5(c). Paragraph 321 reads Recital 58 as saying that fraud detection systems should not be classified as high-risk in general.
- **Article 5(1)(d)** prohibits predicting whether a person will commit a crime based solely on profiling or personality traits. It does not apply to AI that supports a human assessment already based on objective, verifiable facts linked to a criminal activity.
- **EIOPA opinion on AI governance (6 August 2025):** covers insurance AI that is neither prohibited nor high-risk. Paragraphs 3.2 to 3.5 ask insurers to assess each system's impact and set proportionate measures. The criteria include large-scale data, sensitive data, the number of customers affected and possible discrimination.

**Assessment**

Annex III does not name insurance claims fraud detection. Point 5(b) is about creditworthiness, and this system does not assess that. Point 5(c) is about risk assessment and pricing in life and health insurance. This system covers motor, household and building claims, and it does not set prices.

Recital 58 supports this result but does not decide it. It refers to fraud detection systems "provided for by Union law", and I have not shown that this system is one. The stronger argument is that Annex III does not list it.

Article 5(1)(d) needs care, because insurance fraud can be a crime. The prohibition covers predictions based *solely* on profiling or personality traits. The inventory says the system uses claim details, claims history, payment data and invoices, and a specialist reviews every flag. On those facts I do not think the prohibition applies. Isarwall should ask Supplier B to confirm which data drives the score.

The possible harm is greater than the category suggests. A flag delays payment, and an honest customer may be treated as a suspect. Missing fraud is also harmful, because it costs the company and its other customers money. Flagging more claims catches more fraud but delays more honest people, so Isarwall must choose this balance openly and measure it.

I recommend two controls. A specialist should decide on a flagged claim within 5 working days, or a manager must approve more time. This deadline is a proposed company rule, not a legal limit. The Insurance Contract Act (VVG, section 14) makes payment due once the necessary checks are finished. If they take longer than one month, the customer can ask for part payment of the amount likely owed. Customers should also be told that their claim needs an extra check, without being accused of fraud.

I also recommend a data protection impact assessment (DPIA). The need for one comes from GDPR Article 35, not from the AI Act category. The system scores people, and a flag affects their payment, so a high risk to them is likely. A DPIA should be done before use, and this system has run since March 2024. Isarwall should check whether one exists and, if not, carry one out now. That DPIA is a recommended action and is not part of this project.

### Relevant articles

| Article | Why it matters here |
|---|---|
| AI Act 5(1)(d) | Limits on predicting crime from profiling |
| AI Act 6 and Annex III 5(b), 5(c) | Classification |
| EIOPA opinion 3.2 to 3.5 | Impact assessment and proportionate measures |
| GDPR 5 and 6 | Fairness, accuracy and legal basis |
| GDPR 9 | Motor claims can include injury details |
| GDPR 13 and 14 | Telling customers, and also witnesses and injured third parties |
| GDPR 22 | Whether a flag that delays payment is a decision with a similarly significant effect |
| BDSG 37 | Special rule for automated decisions under insurance contracts. Its first case covers decisions that grant the customer's request |
| GDPR 35 | Whether an impact assessment is required |
| Insurance Contract Act (VVG) 14 | When claims must be paid, and part payments after one month |
| DORA 28 and 30 | Dependence on Supplier B |

### Open questions

- **Data used:** does the model use stand-ins for protected characteristics, such as postcode or nationality? The inventory does not say.
- **Unflagged claims:** are they paid without any human check? The inventory does not say. This matters for GDPR Article 22 and section 37 BDSG.
- **Error rate:** how many flagged claims turn out to be honest, and how long is the delay?
- **Impact assessment:** the system has been in use since March 2024. Was a DPIA done? The German authorities' DPIA list names fraud prevention systems, under certain conditions.

### Confidence

Medium. Annex III clearly does not name this use, but I do not know exactly which data drives the score.

---

## AI-03 Customer chatbot

**Key facts:** Pilot since September 2026 on the household insurance pages. Answers questions about products, documents and claim status. No human checks answers before they are sent. Customers can ask for a person at any time. It cannot decide claims or change policies. Supplier C's product uses another company's large language model.

### AI Act category

Transparency duties under Article 50. Not high-risk, based on what the chatbot does today.

### Provider and deployer

Supplier C is the provider, assuming the chatbot is supplied under its name. Isarwall is the deployer, because it uses the chatbot on its own website. If the chatbot carries only Isarwall's name, this must be checked again, because the definition of provider depends partly on whose name is used. The duties in Article 50(1) and (2) fall on the provider.

### Reasoning

**What the sources say**
- **Article 50(1)** puts a duty on *providers*. People must be informed that they are interacting with an AI system, unless this is obvious to a reasonably well-informed person.
- **Article 50(2)** also puts a duty on *providers*. AI-generated text must be marked in a machine-readable way. There is an exception for assistive standard editing.
- **Article 50(5)** requires the information to be clear and given at the latest at the first interaction.
- **Timing:** Article 50 already applied when the pilot started in September 2026.
- **EIOPA opinion, paragraph 2.5** names telling customers that they are interacting with an AI system as a requirement that applies to insurers' other AI systems.

**Assessment**

The chatbot talks directly to customers, so Article 50(1) applies. It is not high-risk, because it answers questions and reports claim status. It does not decide claims, set prices or assess customers, and no Annex III point describes that use.

Customers should see a clear message before the first answer, saying that they are talking to an AI and how to reach a person. I would not rely on it being "obvious", because some customers may not notice. The legal duty is on Supplier C, but customers see Isarwall's website. Isarwall should therefore check that the message is there.

The main risk is wrong information. Nobody checks the answers before they are sent, and a customer may rely on a wrong answer about their cover. As a matter of company policy, Isarwall should take responsibility towards the customer and settle the matter with Supplier C under their contract. I have not analysed German liability law. The chatbot should link to the policy wording and pass questions about individual cover to a person.

A data protection impact assessment is also needed, because the German authorities' DPIA list names customer support by AI. Isarwall should check whether one was done before the pilot. It is a recommended action and not part of this project.

The category must be reviewed if the chatbot starts to decide claims, assess customers or give quotes for accident insurance.

### Relevant articles

| Article | Why it matters here |
|---|---|
| AI Act 50(1), (2), (5) | Transparency |
| AI Act 6 and Annex III 5 | To rule high-risk in or out |
| EIOPA opinion 2.5, 3.2 to 3.5 | Customer transparency and proportionate controls |
| GDPR 5 and 6 | Data minimisation and legal basis |
| GDPR 9 | Customers may type in health details |
| GDPR 13 | Privacy notice in the chat |
| GDPR 28 | Contract with Supplier C, and its use of the language model company |
| GDPR 35 | A DPIA is needed. The German authorities' DPIA list names AI customer support (entry 11) |
| DORA 28 and 30 | Dependence on Supplier C |

### Open questions

- **Current notice:** what does the pilot tell customers today? The inventory does not say.
- **Wrong answers:** who is responsible if the chatbot misstates what a policy covers?
- **Chat data:** how long are chats kept, and can Supplier C or the language model company train on them?
- **Vulnerable customers:** is the route to a person easy to find and use?

### Confidence

Medium. The transparency duty is clear, but the inventory does not say what notice the pilot shows or whose name the chatbot carries.

---

## AI-04 Internal writing assistant

**Key facts:** In use since January 2026 by about 400 staff across all teams. Helps draft, shorten and translate text. Staff read, edit and send everything themselves. There is no written rule yet against entering customer or health data. Supplier D's standard product, not adjusted for Isarwall.

### AI Act category

None of the specific categories for its intended use. AI literacy duties under Article 4 apply.

### Provider and deployer

Supplier D is the provider, because it sells a standard product that Isarwall has not changed. Isarwall is the deployer, because its staff use it at work. Isarwall could become a provider if it used the tool for a high-risk purpose (Article 25(1)(c)), such as having HR compare applicants with it.

### Reasoning

**What the sources say**
- **Article 50(2)** requires *providers* to mark AI-generated text, with an exception for assistive standard editing or where the input is not substantially altered.
- **Article 50(4)** requires *deployers* to disclose AI-generated text published to inform the public on matters of public interest. There is an exception where a person reviews the text and someone holds editorial responsibility.
- **Article 25(1)(c)** makes a company the provider if it changes the intended purpose of a system, including a general-purpose one, so that it becomes high-risk.
- **Article 4** requires measures to support staff AI literacy.

**Assessment**

The assistant helps staff draft, shorten and translate text. No Annex III point describes this use. A staff member reads, edits and sends every text.

Article 50 probably places no disclosure duty on Isarwall for ordinary emails and letters, because Article 50(4) covers text published to inform the public on matters of public interest. Any marking duty under Article 50(2) falls on Supplier D.

A low AI Act category does not mean there is no risk. The main risk is data protection. About 400 staff use the tool, and there is no written rule on what they may enter. Without a rule, each person decides alone whether to paste in a customer's letter. Isarwall also sells accident insurance, so professional secrecy under section 203 StGB may matter.

I recommend a middle way for the Stage 5 policy. Staff may enter their own basic work details, such as name, job title and work email. They must remove details that identify anyone else, and never enter health data about anyone, including themselves. A full ban would be hard to follow in daily work, and free use is too risky. Ordinary personal data, such as a customer's name or address, is also protected by the GDPR, even though it is not special category data. Removing names does not always make data anonymous, so the GDPR can still apply.

The policy should also ban using the tool to compare, score or select applicants, or to evaluate staff. Those uses could move it into the high-risk category.

### Relevant articles

| Article | Why it matters here |
|---|---|
| AI Act 4 | AI literacy for about 400 users |
| AI Act 25(1)(c) | Risk of staff using it for a high-risk purpose |
| AI Act 50(2), (4) | Whether any marking or disclosure duty applies |
| GDPR 5, 6 and 9 | Staff may paste in customer or health data |
| GDPR 28 | Contract with Supplier D |
| German Criminal Code (StGB) 203 | Makes it a crime for staff of private health, *accident* or life insurers to disclose secrets without authority. Subsection 3 allows disclosure to outside service providers where needed. Isarwall sells accident insurance |
| BetrVG 87(1) no. 6 | Works council rights if usage records can monitor staff |
| DORA 28 and 30 | Dependence on Supplier D |

### Open questions

- **Professional secrecy:** does section 203 StGB cover pasting accident insurance data into the tool, and does the contract with Supplier D deal with it?
- **Works council:** was it involved before the rollout in January 2026? The inventory does not say.
- **Supplier D:** does it keep or train on what staff type in?
- **Technical limits:** can the tool block customer or health data, or does Isarwall rely on staff alone?

### Confidence

High for the intended use, because no Annex III point describes it. This would change if staff used the tool for other purposes.

---

## Sources and what was checked

Checked on 27 December 2026. This is a student's analysis, so check the official texts before relying on it.

| Source | How it was checked |
|---|---|
| AI Act Articles 3, 4, 6, 25, 26, 27, 50, 86 and Annex III | Current text on the [AI Act Service Desk](https://ai-act-service-desk.ec.europa.eu/en/ai-act/annex-3), as amended up to 27 July 2026. Definitions, Article 5(1)(d) and Recital 58 were read in the [original 2024 text](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng) |
| [Regulation (EU) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng) | Official text: changes to Articles 4, 6, 27, 111 and 113 |
| [Commission draft guidelines on high-risk classification](https://digital-strategy.ec.europa.eu/en/library/draft-commission-guidelines-classification-high-risk-ai-systems) | Selected paragraphs of the draft, mainly on Annex III. Not read in full |
| [EIOPA opinion on AI governance](https://www.eiopa.europa.eu/document/download/88342342-a17f-4f88-842f-bf62c93012d6_en) (EIOPA-BoS-25-360) | Sections 2 and 3, up to paragraph 3.5 |
| [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng) | Articles 9, 22 and 35 read in full. Articles 4, 5, 6, 13, 14 and 28 checked in part or by title |
| [DORA](https://eur-lex.europa.eu/eli/reg/2022/2554/oj/eng) | Article 2 read in full and Article 28 in part. Articles 17, 19 and 30 checked by title only |
| [SCHUFA ruling, Case C-634/21](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62021CJ0634) | The Court's answer to the first question |
| German laws: [BetrVG 87](https://www.gesetze-im-internet.de/betrvg/__87.html) and [95](https://www.gesetze-im-internet.de/betrvg/__95.html), AGG [1](https://www.gesetze-im-internet.de/agg/__1.html), [6](https://www.gesetze-im-internet.de/agg/__6.html) and [7](https://www.gesetze-im-internet.de/agg/__7.html), BDSG [26](https://www.gesetze-im-internet.de/bdsg_2018/__26.html) and [37](https://www.gesetze-im-internet.de/bdsg_2018/__37.html), [StGB 203](https://www.gesetze-im-internet.de/stgb/__203.html), [VVG 14](https://www.gesetze-im-internet.de/vvg_2008/__14.html) | Federal government website, German text. BDSG 26 and StGB 203 read in part. English descriptions are summaries, not official translations |

**Points checked on 28 December 2026**

| Question | Answer |
|---|---|
| Are the Commission's guidelines on high-risk classification final? | No final version was found by 27 December 2026. This may change |
| Does DORA's exclusion for small insurers cover Isarwall? | No. [Solvency II](https://eur-lex.europa.eu/eli/dir/2009/138/oj/eng) Article 4 sets a premium limit of €5 million, raised to €15 million by [Directive (EU) 2025/2](https://eur-lex.europa.eu/eli/dir/2025/2/oj/eng). Isarwall has about €380 million |
| What does [Case C-34/21](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62021CJ0034) mean for section 26(1) BDSG? | National rules on employee data must be disregarded if they do not meet the conditions of GDPR Article 88, unless they are a legal basis under Article 6(3). The case was about a different German law, but it makes relying on section 26(1) alone risky |
| Does the [German authorities' DPIA list](https://www.datenschutzkonferenz-online.de/media/ah/20181017_ah_DSK_DSFA_Muss-Liste_Version_1.1_Deutsch.pdf) cover these systems? | Yes for three types of use. Entry 11 covers AI that evaluates personal aspects of people, or that steers interaction with them, and names AI customer support. Entry 5 names fraud prevention systems, under certain conditions. Version 1.1 of October 2018 was checked |
