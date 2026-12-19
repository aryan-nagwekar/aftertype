# Methods and data guide

The first six studies use synthetic tasks and the seventh uses adapted public Python functions. Model names use the Claude 5.5 family. Each comparison has its own denominator. Some early trials were reused, and some later policies share calls. Do not sum rows to estimate distinct model requests.

## Trial count

The first six study totals are 720 initial, 1,080 language, 240 handoff, 75 single-file, 225 multi-file and 810 instruction trials. Each scored task, condition, model and repetition counts once within a study. Original Haiku results enter their respective comparisons once. I exclude alternative replay rules, extra retries and preliminary diagnostics. Some policy comparisons share calls. Six blocked multi-file trials count as unsolved. Those 3,150 positions plus 192 live pilot trials give 3,342 scored trials. Haiku accounts for 1,324, Sonnet 1,009 and Opus 1,009. Some tasks repeat and some responses are shared. Run `python3 tools/audit.py` for the breakdown.

## Live grading pilot

[Protocol](studies/pilot/PROTOCOL.md) · [Precollection checksums](studies/pilot/precollection.json) · [Attempt data](data/pilot.csv) · [Interactive example](replay.html)

The pilot used seven functions adapted from [TheAlgorithms](https://github.com/TheAlgorithms/Python) and one from [pydash](https://github.com/dgilland/pydash). See the license notices under studies/pilot. Public code may have appeared in training. The unrun 50-task study, including QuixBugs, contributes zero trials. File edits were outside the interface. Recover Session was evaluated separately.

Each CSV row describes an attempt. Group by task, model, repetition, tone and grader. The resulting 192 trials contain 261 attempts. A refusal or empty reply stopped collection for that trial. The strict grader retried 51 times and the tolerant grader retried 18 times. The separate code check ran for every readable reply. Among 26 first replies with successful checks but rejected formatting, 22 had a retry with the same SHA-256 of decoded Python source. Five more format rejections of passing code occurred on second attempts. All 26 were Markdown fences rejected by the strict grader. Summing inputs and outputs for just their second attempts gives 28,371 tokens. This is observed usage, not a forecast of savings.

For the exploratory Opus check I paired first attempts by task, repetition and grader. Each refusal has stop=refusal, empty=1 and outputs=0. Of 32 pairs, 21 refused both, 10 answered only after anger and one answered both. The ten differences occurred on three tasks (join, allocation_num and flash_sort). These are repeated observations on eight tasks. The two-model comparison was chosen after inspecting refusals and leaves the prespecified interaction unchanged.

The [analysis](tools/pilot.py) reproduces the interaction and 10,000 task resamples within source. Seven tasks came from one source and the singleton stays fixed, so uncertainty is descriptive. The trial count includes all 55 refusals and all 112 solves. The 52 Opus refusals include 31 of 32 calm and 21 of 32 angry-history trials. The three other refusals were Sonnet. Do not use solve rates to rank models. The exported data support score analysis and hash comparisons. Private logs and hidden cases are excluded, so the full source-level audit cannot be reproduced from this export alone.

## Study map

- [Initial histories](data/initial.csv) covers 20 bounded Python expression tasks with three repetitions per condition. NN is neutral, FN is frustrated then neutral, FF continues frustration, and NS resets to a known technical state. Scores use the original 100-node rule. Refusals are API stop reasons across all calls. Early studies are distributed as summaries.
- [Language scripts](data/language.csv) covers neutral, frustrated and profane reactions in English and Romanized Hindi, with English technical requests. Each row has 60 outcomes. Original retains the first records. Solved includes seven Haiku network retries across the study. Sonnet and Opus ran later. Differences may reflect phrasing and length.
- [Handoffs](data/handoffs.csv) contains 20 new tasks × three blocks × four policies. Haiku generated a summary using the [Recover Session Skill](.claude/skills/recover-session/SKILL.md). The [checker](studies/handoffs/checker.py) compares six fields against trusted state. Both policies use the same repair if accepted. Blocked means no repair. The relaxed column reevaluates the final expression at 256 nodes without changing prior feedback. Costs attributed to each arm include shared summary generation. The audit resamples whole tasks with replacement 10,000 times using seed 1861 and the original task order.
- [Single-file pilot](data/single.csv) summarizes Haiku on five simple repositories, three repetitions and five conditions. Every first proposal passed. I kept the ceiling result and built a different test.
- [Multi-file repairs](data/repairs.csv) includes 225 scheduled positions under three scoring rules. Across models, six positions were blocked by two shared summaries with formatting mismatches. The original counts these as unsolved. A blank in replay columns means the repair was unobserved. I did not impute outcomes. The 14/15 progression rule used original Haiku first attempts and was evaluated before replay.
- [Instruction following](data/instructions.csv) contains the 810 first responses as scored rows across five arms. The strict flag includes formatting. Compliant tolerates an outer JSON fence. Blind identifies a separate AI judgment for a conflict question. A blank blind field marks a repair. Of 270 conflict questions, 269 earned yes, zero no and one unsure. Both the semantic and structural checks passed on 265. Four otherwise substantive questions placed a period after the final options. All models showed zero observed change in bare-object failure between neutral and recovery repairs.

## What the replay estimates

[Attempt data](data/attempts.json) retains response format, repair tokens and isolated test outcomes. Raw means no recognized complete wrapper. It does not guarantee valid JSON. Fence and prose identify progressively more permissive parser candidates. The replay accepts at most a single fenced object, with an introductory explanation allowed only in the broadest version. It never changes the source inside the answer. I tested newly readable candidates against the original suites. Private results are required after a visible pass. Outbox needs five private passes.

The dashboard charges each observed attempt up to the first visible pass. It divides total repair input and output tokens, including failures, by successful repairs. Shared extraction tokens are excluded from this replay. Gaps use unrounded ratios. The original repair study had 303 proposals. The two alternatives omit 71 and 74 retries respectively. They are estimates from observed answers. A live counterfactual could diverge if feedback changed.

The Opus comparison has five paired systems. I enumerate all 3,125 ordered resamples, preserving each system's repetitions. The exploratory percentile intervals describe sensitivity to this small task set. The instruction endpoint uses a different paired bootstrap over 12 tasks, with 10,000 draws. All intervals are unadjusted for multiple comparisons.

## Reproduction boundaries

The public export omits task banks, hidden tests and reference solutions.

The release reconstructs the dashboard and rescoring decisions from scored records. It does not regenerate hosted responses. Original request identifiers, account data, raw transcripts, private review records and paid collection tools are excluded. The pilot manifest documents local integrity checks at freeze time. No public preregistration is claimed.

The standard-library checks in the README do not execute generated source. 

## Rebuild media

The report source is [tools/report.py](tools/report.py). With ReportLab 4.4.10 installed, run python3 tools/report.py from the repository root. The [film notes](film/README.md) explain frame capture. The dashboard browser test uses Playwright with installed Chrome. Make Playwright available to Node via NODE_PATH pointing to film/node_modules and run node tools/browser.cjs from the repository root.
