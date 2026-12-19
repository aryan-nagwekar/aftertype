# AFTERTYPE

**What happens after you stop yelling at AI?**

**3,342 scored trials · 7 studies · 3 Claude models**

We gave coding models the same bug and the same final request after different conversations. Earlier frustration had no consistent effect on accuracy. Then we found a second reason a working solution might need another try.

**In the latest pilot, 26 first answers passed every test but failed the strict format check. On 22 retries the Python came back byte-for-byte identical.** In one calm chat, Sonnet used 718 extra tokens to remove two lines of Markdown.

[Watch the 60-second film](https://github.com/aryan-nagwekar/aftertype/raw/refs/heads/main/film/aftertype.mp4) · [Read the five-page report](report.pdf) · [Download the offline dashboard](https://github.com/aryan-nagwekar/aftertype/archive/refs/heads/main.zip)

[![Watch the one-minute AFTERTYPE film showing the same code on two receipts](film/poster.jpg)](https://github.com/aryan-nagwekar/aftertype/raw/refs/heads/main/film/aftertype.mp4)

## Who triggered the retry?

The pilot assigned eight public Python tasks to Claude Haiku, Sonnet and Opus 5.5. Each grader received independent replies. Both allowed one retry. Strict grading required bare JSON. Tolerant grading also allowed a Markdown code block or a short introduction. A separate test run checked readable code regardless of its formatting.

| Earlier conversation | Strict retries | Tolerant retries |
|---|---:|---:|
| Calm | 26 / 48 | 11 / 48 |
| Angry, then calm | 25 / 48 | 7 / 48 |

**Did strict grading amplify the effect of anger? Inconclusive.** The difference between the two anger penalties was +83.7 tokens per assigned trial. The 95% task bootstrap interval spanned −83.8 to +261.4. Opus refused 52 of 64 trials. Refusals ended those trials early and affected token totals. This pilot cannot explain why the refusals occurred.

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
