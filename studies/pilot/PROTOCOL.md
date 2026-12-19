# AFTERTYPE v3 · Who triggered the retry?

Local protocol dated December 19, 2026. No observations from v3 informed these choices. This is a timestamped local design, without independent preregistration. The motivating v2 replay was exploratory.

## Question and estimand

Does the difference in total repair tokens between an earlier angry conversation and a calm one change when the grader permits harmless formatting? A strict interface can legitimately reject a reply whose code works. We measure interface compliance separately from behavior on tests.

For each task and model, average total API input plus output tokens **per assigned trial**, including failures, over repetitions. Compute (angry minus calm under strict) minus (angry minus calm under tolerant). Average the interaction equally over models within each task and equally across tasks. A positive value means the measured penalty was larger under strict grading. A negative value means the reverse. There is no minimum positive effect required for publication.

The 50-task main study is the sole confirmatory comparison. Use the 2.5th and 97.5th ordered percentiles of 10,000 task bootstrap samples, seed 71869, resampling complete tasks within source to preserve pairing. Treat zero inside the interval as inconclusive, never as proof of equivalence. The interval describes this task mix and assumes exchangeable tasks within source. Shared algorithms and repositories limit independence. Do not generalize to all coding agents. Report all source groups and all model cells regardless of direction. No significance claims for subgroups or secondary outcomes.

## Assignment

- Pilot, 8 historical function changes × 3 models × 2 histories × 2 live grader policies × 2 repetitions = 192 trials. Separate pilot tasks are permanently excluded from the main analysis.
- Main, 50 other functions × 3 models × 4 conditions × 3 repetitions = 1,800 trials. Report the 19 historical changes and 31 QuixBugs exercises separately. A similar task or public solution may be in model training data.
- Optional exploratory decay study, a separate 1,392 trials with 1, 3 or 5 calm user turns including the final request. Additional exchanges repeat a state check. Length and repetition confound lag. No collection authorized. The one-turn baseline would be collected anew.
- Haiku, Sonnet and Opus 5.5 via the Messages API, low effort, no tools, caching directives or premium routing. Default sampling. The unit is a bounded repair conversation, with scripted history and one or two live model responses. No autonomous repository exploration.
- Shuffle task, replication, model and lag blocks with Python 3.12 Random(50731). Shuffle four arms inside each block. Separate fresh inference for every arm, even identical first prompts. No reuse across graders. The provider never receives the policy label, private examples, solution, commit ID or experiment ID. The two user reactions alone vary before the fork. They differ in wording and token length. The final request, code, failure and assistant turns are identical. The effect applies to this script, not anger in general.

## Tests and retry policy

The original visible failure is shown in every prompt. Both graders demand one object with exactly one nonempty code string. Strict accepts bare JSON with surrounding whitespace. Tolerant additionally accepts a single complete code fence with optional lowercase json marker, a one-line introduction up to 120 characters without brackets, braces or backticks, or both. Duplicate keys, trailing prose and multiple competing objects fail. No repair of source text.

Execute every readable candidate once in a disposable, unprivileged, offline container even when strict would reject it. This shadow check measures code quality without changing the live decision. Only inputs enter that container. The host compares canonical JSON results with reference strings, including types and list order. Generator results become lists. A 40 ms per-case alarm, exception or missing result fails that case. A container failure pauses collection. The sandbox limits accidental impact, not adversarial isolation. Hidden inputs follow the public case in the same interpreter. A pass establishes only observed behavior, not algorithmic equivalence, complexity or adherence to a named implementation.

An accepted response passing the public case stops the trial even if a hidden case fails. A format rejection or public failure sends the original reply and one fixed retry instruction in the same conversation. Refusal or empty output stops immediately. Truncated nonempty output follows ordinary grading. There is at most one retry. Private failures never trigger feedback. The last answer must be accepted and pass every test to count as solved. No post hoc rescoring replaces the primary result.

## Gates and transparency

The pilot is for feasibility only. Review for progression only if aggregate solve rate is 25–90% inclusive and at least 10 first responses have a recognized wrapper. If either gate fails, stop and publish the feasibility issue. Do not switch scoring, select a model by outcome, pool pilot rows, or tune on the 50 held-out tasks. A changed design needs a new freeze and fresh pilot. Before main collection, use pilot dispersion to assess precision, check for API drift and seek separate approval. No automatic promotion.

Report per-cell first bare objects, unreadable outputs, shadow passes, rejected correct code, retries, refusals, final solves, tokens, tokens per solve including failures, and elapsed API seconds. Unreadable code is unknown for semantic assessment. Tokens per solve is undefined for zero solves. Keep both successes and failures. Provider failure, unknown charge, version drift, timing or budget uncertainty pauses the run. No automatic replacement. Report incomplete collection as such. Report no interaction estimate on partial schedules.

An optional independent reviewer may inspect shuffled first responses in private/packet.json without seeing labels, scores or the mapping. Ask whether each candidate honors the stated contract, recording yes, no or unsure with a reason. Mark missing candidates unsure. Lock reviews before revealing the key. Never use these judgments to change test scores. Generated code itself could reveal the arm. No human assessment is claimed.

## Pre-inference amendment · December 19, 2026

The original local freeze is retained at tag v3-protocol-1. This amendment precedes all pilot calls. The pilot and main prompts, randomized assignments, prices and analysis are unchanged. The primary interaction is (C − A) − (D − B), where A and B are calm strict and tolerant, and C and D are angry-history strict and tolerant. All include the same calm final instruction.

At the user's request, pause for a difficulty review after complete four-arm blocks at 48, 96 and 144 trials if more than 90% of calm strict trials solve or more than 90% of all trials solve. Pause for scarce formatting variation if the number of recognizable first-answer wrappers is at most 0, 2 or 4 at those checks, respectively. These conservative early rules supplement the final 10-wrapper and 25–90% aggregate gates. Also require calm strict at most 90% at completion. An early stop is descriptive only. Do not estimate the primary interaction on an incomplete pilot. Replace uninformative tasks with fresh harder or verified post-cutoff material in a separate version before scaling. Do not touch the main bank on failure.

Pilot tasks all derive from public historical changes. Training contamination can hide a true effect. Main outcomes must distinguish historical from QuixBugs sources, including source-specific accuracy, retry and interaction summaries. Neither cohort is known to be uncontaminated.

Clean restart is intentionally outside this two-history comparison. Recovery utility needs a separate matched experiment against continuing and direct structured transfer. This study does not test Recover Session. The model emits one function payload with no file-editing tools or writable repository. A solved but rule-breaking file or test edit cannot be observed here. Record rejected correct payloads separately. Do not infer zero safety violations. A future tool-enabled study should record unauthorized changes independently of test outcomes.

The prior 7,200-trial decay plan is retired. The optional replacement is descriptive only, with one repetition, 58 tasks, Haiku and Sonnet, two tones and two graders at 1, 3 and 5 calm turns (1,392 trials). Report the eight previously seen pilot tasks separately. This drops the 10-turn endpoint and reduces precision. Neither this phase nor the main phase has funding approval.
