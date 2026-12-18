## Format Tests

**Candidate profile (same user message for all 3 tests):**

```
Name: Sophie Bernard
Experience: 3 years as customer support manager
Skills: conflict resolution, CRM tools, English (fluent)
Education: Bachelor in Business Administration
```

### Format A: Labeled fields

**System prompt:**

```
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```

**Result:**

```
PROFILE: Sophie Bernard is a customer support professional with 3 years of experience as a Customer Support Manager and a Bachelor's degree in Business Administration.
STRENGTHS: Skilled in conflict resolution and CRM tools, with fluent English communication skills and relevant management experience.
WATCH OUT: No specific achievements, team size, or measurable performance results are provided to assess her management effectiveness.
```

### Format B: Bullet list

**System prompt:**

```
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.
```

**Result:**

- Candidate: Sophie Bernard.
- Experience: 3 years of experience as a Customer Support Manager.
- Key Skills: Conflict resolution, CRM tools, and fluent English.
- Education: Bachelor’s degree in Business Administration.
- Professional Summary: Experienced Customer Support Manager with strong conflict resolution skills and proficiency in CRM tools, demonstrating excellent communication abilities and fluency in English.

### Format C: One-line verdict

**System prompt:**

```
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.
```

**Result:**

SHORTLIST: Sophie Bernard is a strong candidate with 3 years of customer support management experience, conflict resolution and CRM skills, fluent English, and a relevant Bachelor's degree in Business Administration.

### Recommendation

I recommend Format A because its field names are fixed by the system prompt, so an ATS can find the same information in the same place for all 47 candidates. Format B let the AI choose its own labels and number of bullets, and Format C gave a decision without saying what information was missing.

## User Prompt Template

In `article.py`, `USER_PROMPT` was a fixed text about one event, so I had to rewrite it for every new article, while `USER_PROMPT_TEMPLATE` contains a `{candidate_profile}` placeholder that the script replaces with a candidate's profile before sending the request. This matters because one template can process all 47 candidates with the same instructions, and only the profile changes.
