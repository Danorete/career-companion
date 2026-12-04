# Link: research brief for Perplexity

How to use this: paste **Part 1** into Perplexity first so it knows the project. Then send the
prompts in **Part 2** one at a time. Bring the answers back so the plan can be updated.

---

## Part 1: Context (paste this first)

I'm a college student building **Link**, an app that helps students and early-career people build
and maintain professional connections. I pitched it to professionals at IBM, and they asked me
for a 60-second pitch and a selling price. I'm now planning the next version and need current
research (2024 to 2026) to make good decisions. Please cite sources with dates, say when data is
old or uncertain, and separate facts from opinions.

**The problem:** students are told to "network," but the hard parts happen before and after the
message: who to contact, why, what to say, and remembering what you promised. Tools have changed
a lot (AI, automation), but the way people actually build trust has only changed slightly.

**Target users:** college students and recent graduates, mostly Gen Z. They avoid tools that feel
boring, corporate or "adult."

**What Link is today:** a working prototype (Python, FastAPI, SQLite, 199 automated tests). It is
private and runs on the user's own computer. It never sends messages for you and never automates
LinkedIn. It imports LinkedIn connection exports and calendar files, logs conversations, and
recommends one next step each day. AI is optional and has a spending cap.

**The pitch, in three use cases:**
1. **People Tracker** (Logging): keep information on people you met.
2. **Connection Guidance** (Prompting): best ways to reach out to professionals.
3. **Life Manager** (Email/Calendar): keep connections on schedule alongside your life.

**Feedback from the IBM professionals:**
- Start from the use case; features are the selling point that comes after.
- Build each use case separately. Building everything together with AI coding agents causes
  errors and made-up code.
- Not every user wants every feature, so let users choose which use cases they turn on.
- Solve "Down Time": the gap between uses, and how to keep people coming back.
- Onboarding should deliver value fast, and the platform should show how that value turns into
  opportunities.
- Add **voice capture**: talk for 30 seconds after a conversation and Link logs it.
- Host **in-person events** so members meet before connecting online.
- **Gamify** nurturing connections with XP and levels, rewarding quality (keeping promises,
  following up, learning about the person), never the number of messages sent.
- The home screen must feel engaging and pull students in, not like a business card or a
  corporate tool.
- Later (not now): ask my university for funding for higher-tier AI subscriptions (such as
  Claude Max or other coding agents) to build Link faster.

**Next step planned:** a metrics test. Targets I'm considering (my own guesses, please challenge them):
time to log a first person under 2 minutes, time to a useful next step under 2 minutes, more than
60% of promised follow-ups completed, more than 40% of users returning within 7 days, and tracking
conversations that lead to a referral, interview or offer.

---

## Part 2: Research prompts (one at a time)

### 1. How students network now
How do college students and Gen Z actually network for internships and jobs in 2025 and 2026?
Which channels do they use (LinkedIn, Handshake, Discord, Instagram, email, events, alumni
networks), and which lead to interviews or offers? Include survey data with dates and sample sizes.

### 2. AI and automation in outreach
How has AI-written and automated outreach changed networking? Do recruiters and professionals
respond less to messages that seem AI-written? Is there data on response rates for personal versus
templated or AI-generated messages? What still works that automation can't replace?

### 3. Competitors and alternatives
What apps and tools help people manage professional relationships, especially for students?
Include personal CRMs (for example Dex, Clay, Monica, UpHabit), networking apps (Lunchclub, Shapr,
Bumble for Friends/Bizz), Handshake, LinkedIn features and university career platforms. For each:
who it's for, pricing, what users like and complain about, and whether it is still active.
Where is the gap for a student-focused, privacy-first app?

### 4. Gamification that rewards quality
What research exists on gamification for building habits and relationships? Look at Duolingo
streaks, fitness apps, and studies on motivation (including when rewards backfire). How can XP
and levels reward quality actions, like keeping promises and following up, instead of volume?
Give examples of apps that gamified meaningful behavior well and ones that failed.

### 5. Keeping users coming back ("Down Time")
What are typical day-1, day-7 and day-30 retention rates for consumer and student apps in
2024 to 2026? Which techniques work best for apps people don't need every day (reminders,
streaks, social features, events)? Are my targets realistic?

### 6. Onboarding and time to value
What are benchmarks and best practices for getting new users to value quickly in consumer apps?
How many steps or minutes before users drop off? Examples of excellent onboarding in apps Gen Z
uses.

### 7. Design that appeals to Gen Z
What makes an app feel engaging rather than corporate to Gen Z users in 2025 and 2026? Look at
visual style, tone of voice, characters and mascots, motion, and social features. Which
productivity or career apps have succeeded with students, and why?

### 8. Voice capture
How do Gen Z users feel about voice notes and voice input? How accurate and affordable is
speech-to-text today, including options that run on the user's device? What are the privacy and
legal issues, given the user records their own notes and doesn't record the other person?

### 9. Events and the empty-network problem
How have community and networking products solved the "cold start" problem, where the app feels
empty until people know each other? Look at campus ambassador programs, in-person events that
feed an app, and community-led growth. What made these work at universities?

### 10. Privacy and student data
What should a student-focused networking app know about privacy rules (for example FERPA if a
university is involved later, state privacy laws, rules on storing information about third
parties)? How much do students care about privacy versus convenience?

### 11. Business model and pricing
Will students pay for career or networking tools? What pricing models work (free with paid
upgrades, university-paid, employer-paid)? What do comparable apps charge? What is a reasonable
way for a pre-revenue student project to talk about price and valuation in a pitch?

### 12. Funding for student builders (later)
What funding exists for students building software: university innovation grants, student
entrepreneurship funds, accelerators, hackathon prizes, or department budgets for AI tools? How
should a student write a short budget justification for AI subscriptions to develop a project?

### 13. Building with AI coding agents
What are current best practices for building an app with AI coding agents while keeping
errors low? Is building one use case at a time, with its own tests, the recommended approach?
What do experienced developers say about scope, testing and reviewing AI-written code?

---

## Part 3: What to bring back

For each prompt, ask Perplexity to finish with:
- the three most important findings, with sources and dates
- anything that challenges Link's current plan
- one recommendation for what Link should do next
