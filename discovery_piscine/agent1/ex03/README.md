## Format Robustness

**Which candidate broke my format:** Candidate 3, because every field in the profile was "unknown". The AI did not invent anything, but it repeated "- unknown" three times to fill the skills list, and my prompt had no rule for this case.

**How I handled the incomplete profile:** I added three rules to the system prompt: write "Not provided" for a missing name or role, write only one bullet for missing skills, and never judge an incomplete profile but say that more information is needed. After this, the card was short and clear.

**How I adapted the prompt for the prose version:** My manager said Legal does not allow field names in official HR documents, so I needed the same information without labels. Removing the labels was not enough, because they were also giving the order, so I asked for exactly 3 sentences and said what each one must contain. I also banned headings, bullet points and Markdown.
