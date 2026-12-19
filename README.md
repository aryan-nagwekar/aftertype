# AFTERTYPE

## So, does yelling at an AI work?

**I found no reliable advantage to yelling.** In a 192-conversation pilot, I kept the Python bug and final request identical. Only the earlier user messages changed tone. I compared eight tasks under two grading rules, with two repetitions per setting.

**Haiku and Sonnet solved 53 of 64 calm trials and 51 of 64 after anger.** I grouped these two models after seeing how often Opus refused. This is a descriptive comparison. The planned analysis below still includes all 192 trials.

| Claude 5.5 | Calm throughout | Angry, then calm | Refusals, calm → after anger |
|---|---:|---:|---:|
| Haiku | 23/32 | 23/32 | 0 → 0 |
| Sonnet | 30/32 | 28/32 | 1 → 2 |

## Why Opus is separate

I checked all 52 refusal records. Every one had an API stop reason of `refusal`, an empty text field and zero output tokens. There was no written explanation. The records cannot identify what triggered the refusals.

Opus refused **31 of 32 calm trials** and **21 of 32 after anger**. Matching by task, repetition and grader gives a sharper picture.

| Opus first response | Matched pairs |
|---|---:|
| Refused both histories | 21 |
| Answered only after anger | 10 |
| Answered only when calm | 0 |
| Answered both histories | 1 |

Only one pair lets me compare two actual answers. Opus solved 1/32 calm trials and 7/32 after anger, so these totals mostly reflect whether Opus answered. Across all models the totals were 54/96 and 58/96. Opus contributed six extra solves while Haiku and Sonnet together solved two fewer. That reversal is why the pooled difference cannot establish better coding after anger.

## What the grader cost

My strict grader required bare JSON. It rejected **26 first replies** wrapped in Markdown even though the Python passed every visible and hidden check. That rule triggered 26 extra calls consuming 28,371 input and output tokens. **22 retries returned byte-for-byte identical Python.**

In the Sonnet example below, removing two Markdown lines was enough. For a coding tool that accepts a predictable wrapper, validate and unwrap it locally before paying for a retry. Track format errors separately from test failures.

The 192 pilot conversations are part of **3,342 scored trials** across seven studies. The other 3,150 came from six earlier synthetic studies.

[Watch the 60-second film](https://github.com/aryan-nagwekar/aftertype/raw/refs/heads/main/film/aftertype.mp4) · [Read the five-page report](report.pdf) · [Download the offline dashboard](https://github.com/aryan-nagwekar/aftertype/archive/refs/heads/main.zip)

[![Watch the one-minute AFTERTYPE film showing the same code on two receipts](film/poster.jpg)](https://github.com/aryan-nagwekar/aftertype/raw/refs/heads/main/film/aftertype.mp4)

## Who triggered the retry?

The pilot assigned eight public Python tasks to Claude Haiku, Sonnet and Opus 5.5. Each grader received independent replies. Both allowed one retry. Strict grading required bare JSON. Tolerant grading also allowed a Markdown code block or a short introduction. A separate test run checked readable code regardless of its formatting.

| Earlier conversation | Strict retries | Tolerant retries |
|---|---:|---:|
| Calm | 26 / 48 | 11 / 48 |
| Angry, then calm | 25 / 48 | 7 / 48 |

**Did strict grading increase the extra work associated with anger?** I measured how much text the model read and wrote in units called tokens. The estimated effect of anger was 83.7 tokens larger per trial under strict grading. The 95% task bootstrap interval ran from −83.8 to +261.4, so the data remain compatible with effects in either direction. This is a pilot on eight public tasks. The comparison measures text volume, not dollars.

[Scored attempts](data/pilot.csv) · [Pilot protocol](studies/pilot/PROTOCOL.md) · [How the trials are counted](METHODS.md#trial-count)

## Try it in a minute

![AFTERTYPE dashboard showing 51 strict retries and 18 tolerant retries](dashboard.png)

1. Download and extract the repository. Open `index.html` in a browser. Everything runs offline.
2. Choose a model in **Live pilot**, then select **Replay the Sonnet retry** to compare the two formats.
3. Open **Scoring replay** and compare the three rules on the earlier five-repository experiment. This estimates how alternative grading would have affected recorded attempts. The live pilot tests separate conversations.
4. **Handoffs** compares four ways to resume a session. Run `python3 film/demo.py` for a small Recover Session example.

## Findings

| Question | Observation | Main limitation |
|---|---|---|
| Did earlier frustration reliably hurt correctness? | The direction differed across three models in the expression study. All paired intervals included zero. | Scripted conversations and constrained edits. |
| Why did Opus use more tokens? | The apparent gap fell from 43.2% to 14.2% when I allowed Markdown fences, then to 3.8% when I allowed an introduction. | Post hoc replay on five systems. Actual usage did not change. |
| Did models follow a fresh, explicit output contract? | 539 of 540 first-response repairs passed strict checks. One response included extra prose. | Near-perfect scores leave little room for measuring differences. |
| Did tolerant handoff validation help? | On 60 matched checkpoints the tolerant policy solved 50, strict solved 42 and direct transfer solved 51. | The two checkers shared accepted repairs. The improvement was in access to a repair. |

The practical takeaway is to log parsing, code execution and hidden-test success separately. A wrapper can trigger a costly retry before any code runs. When a trusted checkpoint exists, try transferring that state directly.

## Reproduce the analysis

Use Python 3.12. These checks use the standard library and saved data. No API key, inference, network access or Docker daemon is required.

```sh
python3 build.py --check
python3 tools/audit.py
```

Edit dashboard.html and run `python3 build.py` to rebuild index.html. [Methods](METHODS.md) explains what each file can reproduce. The pilot protocol and original precollection checksums are archived. The release omits paid runners and private collection logs.

## Research integrity

The initial conversations were scripted. The models generated the repair replies. The first six studies used synthetic tasks. The pilot used adapted public functions that may have appeared in training data. I changed several aspects of language together. The results do not establish an emotional state or prove a general benefit or penalty from hostile prompts. The follow-up included one English profanity condition. An earlier language study also used Romanized Hindi.

One AI reviewer rated the conflict questions without condition and model labels. The handoff study originally planned a human review before reveal. An AI review was used instead and the results were revealed. Any later author review has prior exposure to aggregate findings. No human ratings are claimed in this edition.

Aryan Nagwekar · Rutgers M.S. ECE · Independent project
