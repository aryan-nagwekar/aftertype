# AFTERTYPE · The scoring machine

[Watch the film](aftertype.mp4) · 60 seconds · silent · 1920 × 1080 · 30 fps

AFTERTYPE asks whether earlier shouting changes how well an AI fixes code after the developer calms down. The film illustrates the comparison with two chat histories followed by the same request. The prompts on the machine are scripted examples with censored profanity. Across the tested tasks, the evidence for a consistent change in repair accuracy was inconclusive. See the [report](../report.pdf) for differences by model, evaluation rules and limitations.

The opening is a scripted illustration. The two receipts show excerpts of one observed calm Sonnet trial, selected after inspection. The [interactive replay](../replay.html) compares their formatting and source hash. The first and second attempts consumed 474 and 718 tokens respectively. The colored scanner compares their Python source. The final receipt compares 54 of 96 solves in calm conversations with 58 of 96 after anger. It then breaks down those 192 trials by model and shows how often the same Python came back after a format rejection. The interaction between tone and grader was inconclusive. See the [method](../METHODS.md) and run `python3 tools/audit.py` from the root to verify the counts.

Run `python3 demo.py` from this folder to try the separate Recover Session handoff for a distance calculation offline. The script uses the study's actual checker and expression evaluator. It checks that dropping the failure is caught, verifies a complete handoff, and tests the proposed fix in both argument orders. This example is separate from the [study results](../report.pdf).

## Render from source

Install Node, Chrome and FFmpeg. Run `npm install` here. Open index.html to play the WebGL scene. A paused GSAP timeline controls camera movement, the curved paper strips, button travel and captions in motion.js. All geometry and textures are drawn locally.

Run `npm run preview` for stills and a repeat-seek check. Run `npm run render` to encode 1,800 frames into product.mp4. The renderer refuses to overwrite that file. The selected release render is named aftertype.mp4. The original render used macOS fonts including Impact, Arial Black and Courier New. Fonts and GPU rendering can differ across platforms.
