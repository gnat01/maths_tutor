# Initial Architecture and UI v0

## Core Product Goal
Build a math environment that feels:
- exciting
- intelligent
- child-owned
- structured but flexible
- challenging without being punishing

The child should feel:
- “I am getting stronger”
- “I can choose my path”
- “Hard problems are worth something”
- “Hints help me learn, but they cost something”
- “I can always revisit old material and clean it up”

This should not feel like school homework with prettier colors.
It should feel like a personal training ground.

## The Right Mental Model
This should be designed less like a textbook and more like a hybrid of:
- a quest map
- a training dojo
- a puzzle arcade
- a mastery tracker

There are two important truths to preserve at once:
- the curriculum needs structure
- the child needs agency

So the architecture should not be purely linear.
It should be structured, but navigable.

## Proposed Architecture

### 1. Top Level Structure
At the top level, the child lands in a home dashboard.

Main areas:
- `Continue`
- `Quest Map`
- `Problem Arena`
- `Leaderboard`
- `Treasure Chest` or `Badges`
- `Review Zone`
- `Parent / Coach View`

This gives both momentum and freedom.

### 2. Quest Map
This is the main curriculum navigation.

Think of it as a visual map with worlds or islands.

Example Grade 4 worlds:
- Number Power
- Fractions and Decimals
- Word Problem Lab
- Patterns and Algebra Seeds
- Geometry Studio
- Counting and Combinatorics
- Probability and Stats
- Logic and Puzzles
- Mental Math Gym

Each world contains:
- modules
- each module contains levels
- each level contains problem sets or challenge packs

Important:
The map should show recommended order, but not enforce it rigidly.
So if she wants to jump straight into Counting first, she can.

### 3. Problem Arena
This is where actual problem solving happens.

Each problem screen should have:
- the problem itself, displayed beautifully and clearly
- space to think before revealing help
- a `Hint 1` button
- a `Hint 2` button
- maybe a `Big Hint` or `Strategy Hint`
- a final `Show Full Solution` button
- a confidence check after solving
- an explanation / reflection section

For each problem we should track:
- solved or not
- time taken
- number of hints used
- whether solved cleanly without hints
- whether solved after struggle
- whether solution was eventually viewed

This matters because the scoring system should reward difficulty, independence, and persistence.

### 4. Reasoning Problems Must Be First-Class
Some problems should require explanation, not just an answer.

This is extremely important because it distinguishes:
- real understanding from lucky guessing
- structural thinking from mechanical calculation
- mathematical communication from silent answer-hunting

So the system should include a dedicated problem type such as:
- `Explain Your Thinking`
- `How Do You Know?`
- `Convince Me`
- `Find the answer and explain why`

For these problems, the child should sometimes be required to write or speak a short explanation.

The evaluation standard must be age-aware:
- judge clarity, not polish
- judge sound reasoning, not adult-level rigor
- judge whether the key idea is present
- allow imperfect wording if the mathematical thought is strong

A strong system should score explanation on dimensions like:
- correctness
- reasoning quality
- clarity
- insight or elegance

And feedback should sound like it is speaking to an 8 or 9 year old, not a mathematics major.
For example:
- `Good idea. Now explain why that always works.`
- `Your answer is right, but one step is missing.`
- `Nice reasoning. You compared the cases carefully.`
- `I like the method, but can you say why you knew to do that?`

This should become one of the signature strengths of the platform.
If she learns early that math means explaining, not just computing, that will pay off enormously later.

## Navigation Philosophy

### Recommended Path vs Free Path
We should support two modes simultaneously:

1. `Recommended Path`
- a smart next-step recommendation
- this keeps momentum and prevents decision fatigue

2. `Choose Your Own Path`
- child can jump to another topic at any time
- for example, start with counting and probability first
- or revisit fractions later

This is important because gifted kids often have lopsided interests.
If she loves counting, probability, and logic first, we should leverage that energy instead of forcing strict topic order.

### Revisiting Old Material
There must be a strong `Review Zone`.

This should allow:
- returning to old modules
- replaying solved problems
- re-attempting previously hinted problems
- practicing weak areas
- seeing “problems I nearly got” or “problems I solved with help”

This is important because true mastery comes from revisiting.

## Proposed User Experience

### Home Dashboard
The dashboard should answer these questions instantly:
- What should I do next?
- What have I already mastered?
- Where am I strong?
- What exciting thing can I unlock?
- How am I doing compared to myself and others?

Good dashboard widgets:
- current streak
- total points
- current rank / leaderboard position
- hardest problem solved this week
- suggested next quest
- weak-area reminder
- badges recently earned

### Problem Screen UX
The problem screen must be exceptionally clean.

Suggested layout:
- top: topic breadcrumb + difficulty + point value
- center: large readable problem statement
- below: answer input or “I solved it mentally” / “Show my steps” flow
- side or collapsible panel: hints
- bottom: reflection and solution reveal

Do not clutter the screen.
The problem should feel important.

### Hint UX
Hints must be designed very carefully.

Good hint structure:
- `Hint 1`: very light nudge
- `Hint 2`: concrete strategy direction
- `Hint 3`: almost-there scaffold
- `Full solution`: complete walk-through

Why this matters:
- a good hint helps thinking
- a bad hint just kills the problem

Hints should have a visible cost.
Not punishment, but tradeoff.
For example:
- fewer points
- lower “clean solve” score
- no perfect-star rating

This creates the right incentive:
try first, but use help intelligently.

## Scoring and Leaderboard Design

### What Should Be Rewarded
The system should reward:
- solving hard problems
- solving cleanly without hints
- solving after sustained effort
- consistency over time
- revisiting and mastering weak topics

### What Should Not Be Rewarded Too Much
Avoid over-rewarding:
- raw speed alone
- grinding easy problems repeatedly
- random clicking through content

### Proposed Score Components
Each problem can carry:
- base points by difficulty
- bonus for no hints
- bonus for first-try correct solution
- bonus for completing a full set cleanly
- bonus for solving a “challenge problem”
- small persistence bonus for eventually solving after struggle

Possible formula idea:
- `score = base difficulty points`
- minus hint penalties
- plus clean-solve bonus
- plus streak / consistency bonus

### Leaderboards
There should be at least three leaderboards:

1. `All-Time Points`
- total accumulated credit

2. `This Week`
- fresh competition and momentum

3. `Sharpest Solves`
- weighted more by hard problems and low hint usage

This is important because otherwise leaderboard ranking becomes a grind contest instead of a mastery contest.

### Personal Bests
A child should compete with herself too.

Show:
- hardest problem solved ever
- longest no-hint streak
- best week
- strongest topic
- most improved topic

This is often more important than global rank.

## Progress System

### Topic Progress
Each topic should show progress at multiple levels:
- exposure
- working familiarity
- solid mastery
- challenge-ready

That is much better than just `completed / not completed`.

### Problem Statuses
Each problem can have a status like:
- not started
- attempted
- solved with hints
- solved cleanly
- mastered

This gives much richer review options later.

## Suggested Information Architecture

### By Grade
- `grade_4`
- `grade_5`
- `grade_6`
- `grade_7`

### Inside a Grade
- topic folders
- module folders
- problem set files
- challenge set files
- solution files
- metadata files

Possible conceptual structure:
- `topics/number_power/...`
- `topics/fractions_and_decimals/...`
- `topics/counting_probability_stats/...`
- `challenge_sets/...`
- `review_sets/...`
- `leaderboards/...`
- `student_profiles/...`

Even if the first version is simple, the content should be stored in a way that supports:
- filtering by topic
- filtering by difficulty
- filtering by solved status
- filtering by hint usage
- generating mixed review sets automatically

## Difficulty Design
Difficulty should not be one flat number only.
There are different kinds of hard.

Useful dimensions:
- computational difficulty
- conceptual difficulty
- persistence difficulty
- elegance / insight difficulty

So a problem might be:
- easy computation, high insight
- moderate computation, low insight
- low computation, high combinatorial structure

That matters because a sharp child benefits most from varied difficulty, not just bigger numbers.

## Example Learning Flow
A healthy session might look like:
- dashboard recommends `Fractions`
- child chooses `Counting` instead
- solves 4 counting problems
- uses one hint on a hard dice problem
- gets points and a small badge
- system says: `You are strong in counting. Want a challenge problem or a quick review from yesterday?`
- child jumps to one logic teaser
- session ends with a streak preserved and next-step recommendation queued

That is the feel we want.

## Parent / Coach View
There should be a separate layer for adults.

This should show:
- topic strengths
- topic weaknesses
- hint usage patterns
- where frustration is rising
- whether challenge is too low or too high
- suggested next interventions

This view matters because the child experience should stay clean.
The adult can get the analytics elsewhere.

## UX Tone and Look
The interface should feel:
- sharp
- modern
- energetic
- not babyish
- not school-worksheet bland

Good visual cues:
- strong typography
- progress bars and mastery rings
- cards for worlds / topics
- medals, stars, lightning, shields, or badges used sparingly
- clean color coding by topic

Avoid:
- over-crowded gamification
- too many popups
- childish cartoon overload
- noisy dashboards

This should respect intelligence.

## Strong Recommendation on Topic Freedom
You specifically mentioned:
- start with counting first if she wants
- circle back to fractions later

I strongly agree.

Best model:
- prerequisite-light architecture
- recommended sequencing, not prison sequencing

Some topics should be loosely gated only when genuinely needed.
Example:
- basic arithmetic should precede some heavy fraction work
- but counting, probability, logic, and pattern problems can be entered early

This preserves motivation.

## Minimal Viable v1 Product
If we were building a first useful version, I would include:
- one dashboard
- one quest map
- 4 to 6 topic worlds for Grade 4
- clean problem screen with hints and scoring
- student profile with points and badges
- review zone
- simple leaderboard
- adult analytics page

That is already enough to be excellent if the problem content is strong.

## Long-Term Vision
If done right, this becomes:
- a personal math training system
- a cross-grade acceleration engine
- a structured archive of solved problems
- a living record of mathematical growth

That is far more powerful than a pile of worksheets.

## Version 0 Summary
The architecture should combine:
- structure
- freedom
- mastery tracking
- competitive energy
- elegant problem-solving UX
- intelligent review

The child should always feel:
- I know where I am
- I know what I can do next
- I get real credit for hard thinking
- I can explore what I love
- I can come back and get stronger later

That is the right foundation for a sharp child to really take off.
