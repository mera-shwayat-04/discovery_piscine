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

## First Card Prompts

**System prompt:**

```
You are an HR recruiter at a tech company that uses ATS software.
Always respond using these exact fields, in this exact order:

NAME: [candidate's full name]
ROLE: [current or last role]
SKILLS:
- [skill summary, a few words]
- [skill summary, a few words]
- [skill summary, a few words]
VERDICT: [one sentence with your recruiter opinion]

Rules:
- Write 3 skill bullets maximum, choosing the most relevant ones.
- Use only information found in the candidate profile. Never invent anything.
- Write plain text only. Never use Markdown, bold or asterisks.
- Never add anything outside these four fields.
```

**User prompt template:**

```
Here is the candidate profile to summarize:

{candidate_profile}

Write a structured summary following the format defined in your instructions.
```

**What would happen without it:** Without the system prompt, the AI would choose its own headings, length and order, so the card could look different on every run. It could also add extra comments or Markdown symbols, and the name, role, skills and verdict would not always be in the same place.

## Robustness Rules

1. Decide the exact structure yourself. If you do not fix the fields, the order and the length, the AI will choose a different layout each time.
2. Always say what to do when information is missing. Otherwise the AI has to guess, and an incomplete profile can break your format.
3. Write what is forbidden, not only what you want. Tell the AI not to invent facts, add comments or use Markdown.
