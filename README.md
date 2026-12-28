# AI Governance Programme for a Fictional Munich Insurer

> **Fictional company.** Isarwall Versicherung AG and its suppliers are invented by me for my portfolio. This is a sample project, not legal advice.

I act as AI governance officer for an invented insurer. I review four AI systems, run a small bias test on one of them, recommend a decision and write the rules for using AI safely.

**Start here:** [ai-governance-portfolio.vercel.app](https://ai-governance-portfolio.vercel.app), or open [index.html](index.html) in a browser. It shows the project and all documents on one page.

## Why I made this

I study Data and Society at TUM and want to work in AI governance, compliance and risk. I made this project to show how I turn laws into decisions and rules that people can follow. The page explains the reason behind each rule.

## Main result

The CV screener is **approved with conditions**. Nobody may use it on real applicants yet. The pilot was too small to show bias or fairness, but the same CV scored 45 once and 60 the next time.

## Documents

1. [Company profile](docs/01-company-profile.md)
2. [AI inventory](docs/02-ai-inventory.md)
3. [Risk classification](docs/03-risk-classification.md)
4. [Bias test plan](docs/04-bias-test-plan.md)
5. [Bias test results](docs/05-bias-test-results.md)
6. [Impact assessment](docs/06-impact-assessment-cv-screener.md)
7. [Company rules](docs/07-company-rules.md)

## Run the test

You need Python 3 and a free Google Gemini API key. No extra packages are needed. All CVs are made up.

1. Create a file called `.env` in this folder with one line: `Google_gemini_API_KEY=your-key`
2. Run these commands:

```
cd test
python make_versions.py
python run_test.py pilot
python analyse.py results/pilot-gemini-3.5-flash-lite.jsonl
```

The pilot results are already saved, so `run_test.py pilot` does nothing until you move the files out of `test/results/`. The full test of 480 scorings has not been run. To run it, use `python run_test.py main`.

## Limits

- The test used a stand-in, a short script with Google's Gemini model. It says nothing about a real recruitment product.
- Only a pilot was run: 2 CVs and 64 scorings. It cannot show whether the screener is biased or fair.
- The legal analysis is a student's work. The Commission's guidelines on high-risk AI were still a draft in December 2026.

I used an AI assistant for research, drafting and code. The decisions are mine.

RJ Kesav Chandar, MSc Data and Society, Technical University of Munich
