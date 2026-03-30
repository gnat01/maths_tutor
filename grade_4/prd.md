# PRD: Grade 4 Math Training System v1

## 1. Product Summary
Build a high-quality math training system for a mathematically strong child around Grade 4 level, with enough depth, challenge, and flexibility to create long-term acceleration.

This is not meant to be a worksheet dump.
It is meant to be:
- a structured learning environment
- a problem-solving training ground
- a mastery tracker
- a motivational system
- a launchpad into serious mathematical thinking

The product should make it easy for a child to:
- practice core material
- tackle challenge problems
- choose topics freely when motivated
- revisit old material
- get credit for hard thinking
- explain reasoning, not just submit answers

It should also make it easy for a parent to:
- track progress
- inspect strengths and weaknesses
- protect one student’s progress from another user’s testing
- guide next steps intelligently

## 2. Core User Types

### 2.1 Student
Primary learner.

Needs:
- simple login
- personal progress tracking
- visible points, badges, and leaderboard position
- fun but clean interface
- freedom to explore topics
- structured next-step guidance
- strong problem UX
- supportive hints

### 2.2 Parent / Admin
Secondary user.

Needs:
- separate login
- ability to inspect all student progress
- ability to test the system without corrupting student data
- ability to create or edit profiles
- view of weak areas, hint usage, and mastery state

### 2.3 Test / Demo User
Useful for product testing.

Needs:
- isolated sandbox profile
- no effect on real student leaderboard or progress

## 3. Core Product Goals

### 3.1 Learning Goals
The product should help build:
- deep arithmetic fluency
- strong number sense
- pattern recognition
- word-problem reasoning
- early combinatorics
- probability and statistics intuition
- explanation and justification habits
- confidence with hard problems

### 3.2 Product Goals
The product should:
- feel exciting and polished
- encourage regular practice
- reward difficult and elegant work
- support flexible topic order
- track progress meaningfully
- support reasoning-based evaluation

## 4. Design Principles
- Structure without rigidity.
- Challenge without anxiety.
- Freedom without chaos.
- Reward mastery, not grinding.
- Treat reasoning as first-class.
- Keep the interface sharp, not childish.
- Make review and revisiting natural.

## 5. Required v1 Features

### 5.1 Simple Login and Profile Isolation
This should be in v1.

Reason:
- progress must be separated by user
- you should be able to log in as yourself and test freely
- the child’s history, points, and leaderboard state should remain untouched

v1 login requirements:
- login screen at app entry
- local profile system
- username + passcode or simple password
- role field: `student`, `parent`, `test`
- local profile-specific progress store

v1 does not need:
- OAuth
- email verification
- cloud authentication
- enterprise-grade security

Local profile isolation is enough for now.

### 5.2 Home Dashboard
The student landing page should show:
- continue where you left off
- total points
- current streak
- strongest topic
- most recent badge
- suggested next quest
- one challenge problem recommendation

### 5.3 Quest Map
This is the main curriculum navigation.

Requirements:
- topic worlds shown visually
- recommended order visible
- topic freedom preserved
- locked / suggested / mastered states supported
- child can jump straight to counting or probability if desired

### 5.4 Problem Player
This is the most important screen.

Requirements:
- beautiful readable problem display
- support multiple problem types
- answer input
- hints
- full solution reveal
- reflection prompt
- scoring outcome
- next problem action

### 5.5 Hints System
Requirements:
- multi-level hints
- visible hint cost
- no over-punishment
- hint usage stored per problem

### 5.6 Reasoning Problems
This must be first-class in v1 design, even if the evaluation starts simple.

Problem types should include:
- explain your thinking
- how do you know
- convince me
- find and explain

Requirements:
- text response or dictated response later
- rubric-based evaluation
- age-aware feedback
- partial credit possible

### 5.7 Progress Tracking
Track:
- solved state
- hint usage
- time spent
- streaks
- clean solves
- reasoning quality
- mastery by topic
- hardest solved problem
- review-needed items

### 5.8 Review Zone
Requirements:
- return to old material
- filter by weak area
- filter by solved-with-hints
- filter by not mastered
- replay challenge problems

### 5.9 Leaderboard and Badges
Requirements:
- all-time points
- weekly points
- hardest-problem-weighted leaderboard
- personal bests
- badges for milestones

### 5.10 Parent / Admin View
Requirements:
- inspect student profiles
- topic strengths and weaknesses
- hint usage patterns
- reasoning quality trends
- review recommendations
- safe admin testing mode

## 6. Topic Architecture for Grade 4
Initial Grade 4 worlds:
- Number Power
- Fractions and Decimals
- Word Problem Lab
- Patterns and Algebra Seeds
- Geometry Studio
- Counting and Combinatorics
- Probability and Stats
- Logic and Puzzles
- Mental Math Gym

## 7. Problem Types
The system should support at least these:
- direct answer
- multi-step word problem
- multiple choice
- puzzle / teaser
- estimate first, then solve
- explain your thinking
- convince me / justify
- fill a table or pattern
- count all possibilities
- probability judgment / fairness judgment

## 8. Scoring Model
Scoring should reward:
- difficulty
- low hint usage
- clean solve
- reasoning quality
- sustained effort
- consistency

Scoring should not reward only:
- speed
- volume of easy problems
- repeated grinding

Proposed v1 score factors:
- base difficulty points
- no-hint bonus
- challenge bonus
- explanation quality bonus
- mastery bonus
- review-comeback bonus

## 9. Progress Model
Each problem should support statuses like:
- not started
- attempted
- solved with hints
- solved cleanly
- mastered

Each topic should support mastery levels like:
- exposed
- practicing
- strong
- mastered
- challenge-ready

## 10. Content Model
Each problem should be stored structurally.

Suggested fields:
- `id`
- `grade`
- `topic`
- `module`
- `title`
- `difficulty`
- `problem_type`
- `prompt`
- `answer_type`
- `correct_answer`
- `alternate_answers`
- `hint_1`
- `hint_2`
- `hint_3`
- `full_solution`
- `skills`
- `points`
- `reasoning_required`
- `reasoning_rubric`
- `tags`
- `unlock_rules`

## 11. Storage Architecture
For v1, keep storage simple and local.

### 11.1 Content Storage
Store problems in structured files, likely JSON or YAML.

Suggested structure:
- `topics/<topic>/<module>/problems/*.yaml`
- `challenge_sets/*.yaml`
- `review_sets/*.yaml`

### 11.2 User/Profile Storage
Store local profile data in JSON or SQLite.

Needs to persist:
- user identity
- role
- points
- streak
- solved problems
- hints used
- reasoning scores
- badge history
- leaderboard totals

SQLite is probably the best v1 choice because:
- simple
- local
- structured
- easy to query

## 12. Proposed Directory Structure
Inside `grade_4/`:
- `prd.md`
- `grade_4_plan_v0.md`
- `initial_arch_and_ui_v0.md`
- `app/`
- `content/`
- `content/topics/`
- `content/challenge_sets/`
- `content/review_sets/`
- `content/badges/`
- `data/`
- `data/profiles/` or `data/app.db`
- `assets/`
- `assets/icons/`
- `assets/theme/`
- `docs/`
- `scripts/`

## 13. UI / UX Architecture

### 13.1 Main Screens
- Login
- Student Dashboard
- Quest Map
- Topic World
- Module View
- Problem Screen
- Review Zone
- Leaderboard
- Badges / Trophy Case
- Parent / Admin Dashboard

### 13.2 Navigation Style
- recommended next step visible
- free topic jumping allowed
- breadcrumbs throughout
- strong return path to dashboard
- clear review shortcuts

### 13.3 UX Tone
The interface should feel:
- smart
- clean
- energetic
- not babyish
- not cluttered

## 14. Reasoning Evaluation System
This should be designed now even if implementation is phased.

### 14.1 v1 Minimum
- store reasoning responses
- allow manual parent/admin review
- simple rubric scoring

### 14.2 v1.5 / v2
- AI-assisted explanation scoring
- age-aware feedback style
- identify missing reasoning steps
- reward elegance and structure

### 14.3 Rubric Dimensions
- correctness
- reasoning quality
- clarity
- completeness
- insight / elegance

## 15. Suggested Technical Stack for v1
Fastest strong path:
- Streamlit frontend
- local SQLite database
- YAML or JSON content files
- Python scoring engine

Why:
- fast to build
- easy to iterate
- enough for one-child or small-family use
- can evolve later into a more custom app if needed

## 16. Recommended Build Phases

### Phase 1: Foundations
Build:
- login screen
- profile system
- SQLite storage
- content schema
- minimal dashboard

### Phase 2: Core Learning Loop
Build:
- quest map
- topic page
- problem player
- hints system
- scoring system

### Phase 3: Progress and Motivation
Build:
- leaderboard
- badges
- streaks
- review zone
- personal bests

### Phase 4: Reasoning Layer
Build:
- explanation problems
- rubric storage
- parent review UI
- reasoning score display

### Phase 5: Parent Intelligence Layer
Build:
- parent dashboard
- weak area reporting
- topic mastery analysis
- next-step recommendations

## 17. Content Rollout Strategy
Do not try to build all Grade 4 content at once.

Start with 3 flagship worlds:
- Number Power
- Counting and Combinatorics
- Probability and Stats

Why:
- strongest alignment with current motivation
- strong mathematical payoff
- easy to create engaging challenge ladders

Then expand to:
- Word Problem Lab
- Logic and Puzzles
- Fractions and Decimals
- Geometry Studio
- Patterns and Algebra Seeds
- Mental Math Gym

## 18. Success Criteria for v1
The product is working if:
- child wants to come back voluntarily
- hard problems feel rewarding, not punishing
- profile isolation works cleanly
- leaderboard and badges motivate without causing nonsense grinding
- parent can see what is actually being learned
- reasoning problems produce meaningful explanations, not only answers
- topic freedom does not destroy overall progression

## 19. Non-Goals for v1
Do not try to build:
- multi-tenant SaaS
- advanced cloud auth
- classroom management
- full speech pipeline
- giant analytics backend
- all grades at once

## 20. Final Recommendation
Build this as a focused, beautiful Grade 4 system first.

That means:
- one strong app
- one child-centered experience
- one clean parent layer
- one powerful content schema
- one excellent core loop

If that works, Grades 5 to 7 become an expansion problem, not a reinvention problem.

## 21. Immediate Next Build Step
The immediate next step should be:
1. scaffold the Grade 4 app
2. implement login and profile isolation
3. define the content schema
4. create the first 3 topic worlds
5. build the problem player

That is the correct path to turning the idea into a real product.
