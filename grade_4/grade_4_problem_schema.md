# Grade 4 Problem Schema

This file is the quick authoring reference for Grade 4 YAML problems.

## Core Shape

Each problem should look like this:

```yaml
- id: np_001
  topic: number_power
  module: module_01
  title: Elegant Multiplication
  difficulty: medium
  problem_type: direct_answer
  prompt: What is 25 x 16? Try to solve it elegantly, not by long multiplication.
  answer_type: integer
  correct_answer: 400
  hint_1: Think about 16 as 4 x 4.
  hint_2: What is 25 x 4 first?
  hint_3: Build from 100.
  full_solution: 25 x 16 = 25 x 4 x 4 = 100 x 4 = 400.
  skills: [mental_math, multiplication, structure]
  points: 20
  reasoning_required: false
```

## Required Fields

- `id`
- `topic`
- `module`
- `title`
- `difficulty`
- `problem_type`
- `prompt`
- `answer_type`
- `correct_answer`
- `hint_1`
- `hint_2`
- `hint_3`
- `full_solution`
- `skills`
- `points`
- `reasoning_required`

## Canonical Values

### `topic`

Use one of:

- `number_power`
- `counting_and_combinatorics`
- `probability_and_stats`

### `module`

Current common values:

- `module_01`
- `extra_problems`

### `difficulty`

Use one of:

- `easy`
- `medium`
- `hard`

### `problem_type`

Currently used:

- `direct_answer`
- `explain_your_thinking`
- `count_all_possibilities`

Notes:

- `direct_answer`: normal numeric or short-answer question
- `explain_your_thinking`: child must explain reasoning
- `count_all_possibilities`: counting/combinatorics style question

### `answer_type`

Use one of:

- `integer`
- `fraction`
- `free_text`

Notes:

- `integer`: accepts `8`, `8.0`, `8.00`, etc.
- `fraction`: accepts exact fractions like `1/6` and close decimals like `0.1667`
- `free_text`: used for reasoning/explanation answers

## ID Conventions

Use topic-based prefixes:

- `np_...` for `number_power`
- `cc_...` for `counting_and_combinatorics`
- `ps_...` for `probability_and_stats`

For extra problems:

- `np_extra_001`
- `cc_extra_001`
- `ps_extra_001`

Rules:

- every `id` must be globally unique
- never reuse an old `id` for a different problem

## Skills

`skills` is a free tag list. It is not strictly validated yet, but consistency matters.

### Skills currently in use

- `mental_math`
- `multiplication`
- `structure`
- `reasoning`
- `explanation`
- `addition`
- `compensation`
- `subtraction`
- `counting_up`
- `division`
- `fractions`
- `distributive_property`
- `patterns`
- `multiplication_facts`
- `inverse_operations`
- `invariance`
- `powers_of_two`
- `decomposition`
- `simplification`
- `money`
- `place_value`
- `scaling`
- `word_problems`
- `counting`
- `dice`
- `order`
- `permutations`
- `pairs`
- `grid_paths`
- `codes`
- `selection`
- `sequences`
- `colors`
- `geometry_counting`
- `strategy`
- `multiplication_principle`
- `probability`
- `fair_games`
- `number_theory`
- `complements`
- `statistics`
- `mean`
- `median`
- `mode`
- `range`
- `coins`
- `certain_impossible`
- `backgammon`
- `comparison`
- `tree_diagrams`
- `binary_patterns`

### Guidance

- prefer existing tags when possible
- add new tags only when they really capture a distinct skill
- use 1 to 4 tags per problem

## Points Guidance

Suggested ranges:

- `easy`: 10 to 15
- `medium`: 20 to 30
- `hard`: 35 to 40

Use judgment:

- explanation-heavy problems can deserve more points
- elegant multi-step problems can deserve more points than routine ones

## Hints Guidance

Hints should escalate gently:

- `hint_1`: small nudge
- `hint_2`: stronger structure clue
- `hint_3`: almost there, but still not the full solution

Avoid:

- giving away the final numeric answer too early
- repeating the prompt in different words
- writing hints that are more confusing than the problem

## Solution Guidance

`full_solution` should be:

- correct
- concise
- readable by a strong 8-9 year old
- explicit enough that a parent can review it quickly

For reasoning problems:

- the solution should model a good explanation
- it should not sound like a university proof

## Reasoning Problems

If the problem requires explanation:

- set `problem_type: explain_your_thinking`
- set `answer_type: free_text`
- set `reasoning_required: true`

If the problem is mainly a numeric answer:

- use `reasoning_required: false`

## Example: Direct Answer

```yaml
- id: ps_extra_002
  topic: probability_and_stats
  module: extra_problems
  title: Chance of Rolling a 5
  difficulty: easy
  problem_type: direct_answer
  prompt: What is the probability of rolling a 5 on a fair die?
  answer_type: fraction
  correct_answer: 1/6
  hint_1: A fair die has 6 equally likely outcomes.
  hint_2: Only one face is a 5.
  hint_3: Favorable outcomes over total outcomes.
  full_solution: A fair die has 6 equally likely outcomes, and only one of them is a 5, so the probability is 1/6.
  skills: [probability, dice]
  points: 15
  reasoning_required: false
```

## Example: Reasoning Problem

```yaml
- id: np_extra_002
  topic: number_power
  module: extra_problems
  title: Why Multiply by 9 This Way?
  difficulty: medium
  problem_type: explain_your_thinking
  prompt: Explain why multiplying by 9 can be done by multiplying by 10 and then subtracting the number once.
  answer_type: free_text
  correct_answer: Because 9 is one less than 10, so 9 groups are 10 groups minus 1 group.
  hint_1: Compare 9 with 10.
  hint_2: Think in groups of the same number.
  hint_3: 9 x n = 10 x n minus what?
  full_solution: Since 9 = 10 - 1, multiplying by 9 means taking 10 groups and removing 1 group. So 9 x n = 10 x n - n.
  skills: [multiplication, reasoning, structure]
  points: 30
  reasoning_required: true
```
