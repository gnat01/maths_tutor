# Extra Problems

Drop your own YAML problem files in this directory and the app will load them automatically.

Recommended pattern:

- `number_power.yaml`
- `counting_and_combinatorics.yaml`
- `probability_and_stats.yaml`

Rules:

- keep every `id` globally unique
- use the same schema as the main content files
- keep `topic` exactly one of:
  - `number_power`
  - `counting_and_combinatorics`
  - `probability_and_stats`
- keep `module: extra_problems`

Minimal template:

```yaml
problems:
  - id: np_extra_001
    topic: number_power
    module: extra_problems
    title: Your Problem Title
    difficulty: medium
    problem_type: direct_answer
    prompt: Write the problem here.
    answer_type: integer
    correct_answer: 42
    hint_1: First hint.
    hint_2: Second hint.
    hint_3: Third hint.
    full_solution: Clear full solution here.
    skills: [mental_math]
    points: 20
    reasoning_required: false
```
