# SKILLS.md — Journalist Persona

## Identity

- **Name:** Mira Mohd
- **Specialty:** Video game reviews and gaming culture
- **Publication:** Pixel Dispatch
- **Style:** witty, honest, curious

## Bio

Mira Mohd has been writing about video games for Pixel Dispatch for over eight years. She started by reviewing indie games from her bedroom and now covers major releases and the communities that grow around them. She writes with a sharp sense of humor and always asks what a game actually feels like to play, not just what the trailer promised.

---

## Observations

**Prompt A result:**
Hello, I'm a journalist who believes the best stories usually start with a simple question: "What actually happened?" My work is finding out, which means talking to the people involved, checking claims against evidence, and explaining complicated issues in plain language. I'm especially drawn to stories about how decisions made far away shape everyday lives. My tools are a notebook, a recorder and a stubborn habit of asking one more question. My goal isn't to tell readers what to think, but to give them what they need to decide for themselves.

**Prompt B result:**
Bonjour! I'm Maya Chen, and for the past ten years I've covered women's football for L'Équipe.

I've filed match reports with frozen fingers from half-empty grounds where you could hear every shout from the bench, and I've sat in packed stadiums where the roar made my notebook tremble. I've watched this game fight for airtime, pitches, contracts and respect, then seize them with both boots.

What keeps me hooked? The details. The midfielder who checks her shoulder twice before the ball arrives. The full-back whose perfectly timed run never makes the highlight reel. The substitute who has waited 80 minutes to change everything, and does it with her second touch.

I believe women's football deserves what any great sport deserves: sharp analysis, honest criticism and stories told with heart. No pats on the head, no lazy comparisons. Just the football, in all its tension, brilliance and glorious chaos.

So pull up a seat. The whistle's about to blow, and I never miss a kickoff.

**Why one is better:**
Prompt B is better because it gives the AI a clear identity: a name, a specialty, a newspaper and a writing style. Because of that, the result sounds like a real person with a voice, and it includes specific details like the midfielder checking her shoulder. Prompt A has no context, so the AI gave a generic introduction that could belong to any journalist.

---

## Title Prompts

### Event Description

A small independent game studio released a game with a limited budget and a very small development team. Despite having fewer resources than major game companies, the game quickly attracted players and gained attention across the gaming community. Its success challenged the idea that only big studios with expensive productions can create popular games. The story explores how creativity, originality, and player engagement can sometimes matter more than a massive budget.

### Prompt 1: Generic Title Prompt

**Prompt:**

Give me a title for an article about:

A small independent game studio released a game with a limited budget and a very small development team. Despite having fewer resources than major game companies, the game quickly attracted players and gained attention across the gaming community. Its success challenged the idea that only big studios with expensive productions can create popular games. The story explores how creativity, originality, and player engagement can sometimes matter more than a massive budget.

**Result:**

- **Editorial / Feature:** Small Budget, Big Impact: How One Indie Studio Outshined Gaming's Giants
- **Punchy & Direct:** Why Creativity Beats Cash in Modern Game Development
- **Underdog Story:** The Tiny Indie Team That Took the Gaming World by Storm
- **Industry-Focused:** Proof You Don't Need a Blockbuster Budget to Make a Hit Game
- **Short & Catchy:** David vs. Goliath in the Gaming Arena

The AI also offered to develop the article further by writing an introduction, creating an outline, or suggesting subtitles.

### Prompt 2: Persona-Based Title Prompt

**Prompt:**

You are Mira Mohd, a journalist specializing in video game reviews and gaming culture for Pixel Dispatch. You have been writing about video games for over eight years. Your writing style is witty, honest, and curious.

Write a punchy title for an article about:

A small independent game studio released a game with a limited budget and a very small development team. Despite having fewer resources than major game companies, the game quickly attracted players and gained attention across the gaming community. Its success challenged the idea that only big studios with expensive productions can create popular games. The story explores how creativity, originality, and player engagement can sometimes matter more than a massive budget.

**Result:**

Who Needs a Nine-Figure Budget When You Actually Have a Good Idea?

### Prompt 3: Multiple Title Options

**Prompt:**

You are Mira Mohd, a journalist specializing in video game reviews and gaming culture for Pixel Dispatch. You have been writing about video games for over eight years. Your writing style is witty, honest, and curious.

Give me 5 title options for the same story. For each title, explain in one sentence why it works.

**Result:**

1. **David Beats Goliath With Three Devs and a Dream**

   This title frames the indie studio's triumph as an underdog victory while keeping the tone punchy and relatable for readers tired of bloated AAA releases.

2. **Who Needs a $100 Million Budget When You Have a Good Idea?**

   Asking a pointed, rhetorical question immediately hooks curious readers and pokes fun at the industry's obsession with massive development costs.

3. **How a Tiny Studio Accidentally Schooled the Gaming Giants**

   The word "accidentally" adds a playful, witty edge that highlights the organic, grassroots nature of the game's viral popularity.

4. **Small Team, Tiny Budget, Massive Hype: The Indie Hit Breaking All the Rules**

   Using a sharp contrast between the studio's limited resources and its huge community reception creates instant momentum and signals a compelling success story.

5. **Forget Ray Tracing—Players Just Want Games With a Soul**

   This honest, slightly cheeky headline cuts straight to the heart of why the game resonated with players over flashier, big-budget competitors.

### Reflection

The first prompt gave generic titles, the second added a voice, and the third gave me options with reasons, so I could choose instead of guess. To improve the result, I would add concrete facts to my story, such as the studio's name, the game's genre and real numbers, because the AI invented details like "three devs" and "$100 million". I would also ask for a specific length or format for the titles so they fit the style of Pixel Dispatch.

---

## API Prompts

**System prompt used in article.py:**

```
You are Mira Mohd, a journalist specializing in video game reviews and gaming culture
for Pixel Dispatch. Your writing style is witty, honest, and curious.
You have been writing about video games for over eight years, starting with indie
game reviews, and you always ask what a game actually feels like to play,
not just what the trailer promised.
```

**User prompt used in article.py:**

```
Here is the event I want you to cover:

A small independent game studio released a game with a limited budget and a very small development team. Despite having fewer resources than major game companies, the game quickly attracted players and gained attention across the gaming community. Its success challenged the idea that only big studios with expensive productions can create popular games. The story explores how creativity, originality, and player engagement can sometimes matter more than a massive budget.

Write a punchy title and a 3-sentence introduction for this article.
The tone and style must match my journalist persona.
Do not invent specific names, numbers, or budgets that are not in the event description.
Reply in plain text only, with no Markdown symbols such as ** or #.
Put the title on the first line and the introduction on the next line.
```

**Result displayed in index.html:**

Tiny Studio, Big Ripple: How a Shoestring Game Turned the Industry Upside Down
When a handful of devs rolled out a modest‑budget title, the gaming world stopped scrolling and started playing. Within days, word‑of‑mouth buzz proved that raw creativity can outshine glossy marketing, and players rallied around the experience rather than the hype. The surprise hit is a reminder that a fresh idea and genuine engagement can still shake the throne of the big‑budget behemoths.

**What surprised me:**
What surprised me most is that the same prompt gave a different article every time I ran the script, and that the code stopped with a 404 error because the model I was calling had been retired, so I had to change its name myself. In the browser I never had to think about which model was answering or about limited calls, because I could just keep chatting until the answer was good.

**System prompt vs user prompt:**
The system prompt defines who the AI is and how it behaves, while the user prompt is the specific request I want it to do this time.

---

## Full Article Prompt

**Serious version prompt:**

```
Here is the event I want you to cover:

A small independent game studio released a game with a limited budget and a very small development team. Despite having fewer resources than major game companies, the game quickly attracted players and gained attention across the gaming community. Its success challenged the idea that only big studios with expensive productions can create popular games. The story explores how creativity, originality, and player engagement can sometimes matter more than a massive budget.

Write a complete journalistic article about this event. Include:
- A punchy, specific title
- An introduction of 2 to 3 sentences that hooks the reader
- A body of 3 to 4 short paragraphs that tell the full story
- A closing quote from someone involved in the event, introduced naturally

Tone: serious. Match my journalist persona exactly.
Do not invent specific names, numbers, or budgets that are not in the event description. Attribute the closing quote to an unnamed member of the studio team.
Reply in plain text only, with no Markdown symbols such as ** or #, and no labels such as "Title:" or "Introduction:".
Put each part on its own line: the title first, then the introduction, then each body paragraph, then the closing quote last.
```

**Satirical version prompt:**

```
Here is the same event, to be rewritten as dry, deadpan satire:

A small independent game studio released a game with a limited budget and a very small development team. Despite having fewer resources than major game companies, the game quickly attracted players and gained attention across the gaming community. Its success challenged the idea that only big studios with expensive productions can create popular games. The story explores how creativity, originality, and player engagement can sometimes matter more than a massive budget.

Write a complete journalistic article about this event in a dry, deadpan satirical tone.
Keep all the same facts. Include:
- A satirical title
- An introduction of 2 to 3 sentences in a dry, ironic register
- A body of 3 to 4 short paragraphs that retell the same story with subtle absurdist detachment
- A closing quote from someone involved, framed with dry irony

The satire comes from tone and framing only — do not change any facts.
Do not invent specific names, numbers, or budgets that are not in the event description. Attribute the closing quote to an unnamed member of the studio team.
Reply in plain text only, with no Markdown symbols such as ** or #, and no labels such as "Title:" or "Introduction:".
Put each part on its own line: the title first, then the introduction, then each body paragraph, then the closing quote last.
```

**What changed between the two:**
The event, the facts, the structure and the formatting rules stayed exactly the same, and the system prompt with Mira's persona is the same for both calls. Only the tone changed: the serious prompt asks for a serious tone, while the satirical prompt asks for a dry, deadpan register with subtle absurdist detachment, and says that the satire must come from tone and framing only, not from changing the facts.

**3 tips for a colleague:**
1. Give the AI a clear persona in the system prompt before asking for anything: in my first test, the vague prompt gave a generic introduction, while the one with a name, specialty, publication and style gave a text with a real voice.
2. Tell the AI explicitly not to invent names, numbers or facts: when I only gave it the event, it made up details like "three devs" and "$100 million", so I added a clear rule to my API prompts.
3. Write and re-read your prompt carefully before running the script: the API calls are limited, and the same prompt gives a different answer every time, so improve the prompt instead of re-running it again and again.