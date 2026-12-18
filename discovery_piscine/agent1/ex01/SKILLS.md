# SKILLS.md — HR Recruiter

## Chosen Approach

I test my prompt on one candidate, look at the answer, and turn each correction into a rule in the system prompt instead of fixing the output by hand. In my tests, the system prompt removed the changing headings, the opinions and the recommendations, and gave me the same short format every time. This matters for 47 candidates because I write the rules once and only change the candidate's data in the user prompt, so the committee can compare the summaries easily.

## Chosen Format

```
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```

I chose this format because the same three fields appear in the same order every time, which makes the summaries easy for an ATS to read and easy for the committee to compare.
