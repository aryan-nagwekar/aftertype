# AFTERTYPE

## So, does yelling at an AI work?

**We found no consistent evidence that yelling improved or hurt coding accuracy.** To test whether anger lingered, we held the bug and final request constant and varied the tone of earlier messages.

Across seven studies we scored 3,342 trials with Haiku, Sonnet and Opus. The latest pilot compared 96 calm conversations with 96 that started angry and ended calmly. Each group included the same eight Python tasks and two grading rules.

| Claude 5.5 | Calm throughout | Angry, then calm | Refusals, calm → after anger |
|---|---:|---:|---:|
| Haiku | 23/32 | 23/32 | 0 → 0 |
| Sonnet | 30/32 | 28/32 | 1 → 2 |
| Opus | 1/32 | 7/32 | 31 → 21 |
| **All models** | **54/96** | **58/96** | **32 → 23** |

Why don't the four extra solves settle it? Haiku tied, Sonnet solved two fewer, and Opus solved six more. Opus also refused ten fewer requests after anger, so it had more chances to produce code. We don’t know why it refused.

**Sometimes the code was already right.** In one calm conversation, Sonnet passed all five checks. The grader asked it to try again because the reply included two lines of Markdown. The second answer removed those lines and kept every byte of Python.

That pattern repeated. The strict grader rejected 26 working first answers for formatting. **In 22 of those trials, the retry returned identical code.** If you build a coding tool, record formatting errors and failing tests separately. When the format allows it, extract the code and test it before paying for a second answer.

[Watch the 60-second film](https://github.com/aryan-nagwekar/aftertype/raw/refs/heads/main/film/aftertype.mp4) · [Read the five-page report](report.pdf) · [Download the offline dashboard](https://github.com/aryan-nagwekar/aftertype/archive/refs/heads/main.zip)

[![Watch the one-minute AFTERTYPE film showing the same code on two receipts](film/poster.jpg)](https://github.com/aryan-nagwekar/aftertype/raw/refs/heads/main/film/aftertype.mp4)

## Who triggered the retry?

The pilot assigned eight public Python tasks to Claude Haiku, Sonnet and Opus 5.5. Each grader received independent replies. Both allowed one retry. Strict grading required bare JSON. Tolerant grading also allowed a Markdown code block or a short introduction. A separate test run checked readable code regardless of its formatting.

| Earlier conversation | Strict retries | Tolerant retries |
|---|---:|---:|
| Calm | 26 / 48 | 11 / 48 |
| Angry, then calm | 25 / 48 | 7 / 48 |

**Did strict grading increase the extra work associated with anger?** We measured how much text the model read and wrote in units called tokens. The estimated effect of anger was 83.7 tokens larger per trial under strict grading. The 95% task bootstrap interval ran from −83.8 to +261.4, so the data remain compatible with effects in either direction. This is a pilot on eight public tasks. The comparison measures text volume, not dollars.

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
| Why did Opus use more tokens? | The apparent gap fell from 43.2% to 14.2% when we allowed Markdown fences, then to 3.8% when we allowed an introduction. | Post hoc replay on five systems. Actual usage did not change. |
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

The initial conversations were scripted. The models generated the repair replies. The first six studies used synthetic tasks. The pilot used adapted public functions that may have appeared in training data. We changed several aspects of language together. The results do not establish an emotional state or prove a general benefit or penalty from hostile prompts. The follow-up included one English profanity condition. An earlier language study also used Romanized Hindi.

One AI reviewer rated the conflict questions without condition and model labels. The handoff study originally planned a human review before reveal. An AI review was used instead and the results were revealed. Any later author review has prior exposure to aggregate findings. No human ratings are claimed in this edition.

Aryan Nagwekar · Rutgers M.S. ECE · Independent project
