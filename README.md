# The Jirgenson Model: canon and operating prompt

Companion files to the book by Martin Jirgenson, *Steer, Don't Guess. Setting Priorities, Reading the Numbers and Correcting Course in Business and Life. The Jirgenson Model* (English edition 1.1, 2026).

## The book and the method

- **The book:** [Steer, Don't Guess on Amazon](https://www.amazon.com/dp/B0HPBR6BNX) (Kindle, paperback, hardcover). [Read Chapter 1 free](https://mjirgensons.github.io/blog/free-sample/).
- **The site:** [mjirgensons.github.io](https://mjirgensons.github.io/), with articles that apply the model to real situations, for example [levers of control](https://mjirgensons.github.io/blog/levers-of-control/), [backward planning](https://mjirgensons.github.io/blog/backward-planning/) and [how to prevent AI hallucinations](https://mjirgensons.github.io/blog/how-to-prevent-ai-hallucinations/).
- **What the model is:** [The Jirgenson Model, a management method for small business](https://mjirgensons.github.io/blog/jirgenson-model-management-method/).
- **The author:** [Martin Jirgenson](https://mjirgensons.github.io/author/) on [Goodreads](https://www.goodreads.com/author/show/73234443.Martin_Jirgenson) and [LinkedIn](https://www.linkedin.com/in/martin-jirgenson-3098609a/); ORCID [0009-0001-3034-3552](https://orcid.org/0009-0001-3034-3552).

## Files

- `jirgenson_canon_v1.0_en.txt`: the canon of the model (Appendix H of the book). A compact rulebook, sections §0 to §16, canon-id JMC-1.
- `jirgenson_prompt_v1.5-c_en.txt`: the operating prompt, current version. Use this one. It tells the assistant how to work with the canon. It is written in English; the assistant replies in the language you write in. This is the exact file that produced the results in the Experiment section below (byte for byte the same as `experiments/E5-blind-test-2026-10/prompt/operating_prompt_v1.5-c.md`, SHA-256 `36ab059b…a269477`).
- `jirgenson_prompt_v1.1_en.txt`: the earlier version printed in the book (Appendix I, edition 1.1). Kept so that the book's reference stays valid; it corresponds to the tested version v1.3-c (three small differences, listed in `STUDY.md`). If you already use it, switching to v1.5-c needs nothing else: same canon, same steps.
- `youtube-channel-system/`: **new, preview v0.3.** A ready folder that lets Claude (Claude Code) run a YouTube channel by the Jirgenson Model: an audit, goals with zones, a forecast before every video and a six-gate diagnosis of where it stopped. It reads only and never publishes. Download [the .zip](youtube-channel-system/jirgenson-youtube-system-v0.3.zip); plain-language description on [the tools page](https://sundeco.ca/steer-dont-guess/tools/youtube-channel-system/).

## How to use

1. Download the canon and the prompt v1.5-c (Download or Raw, then save).
2. Open a new conversation with a language model (an assistant).
3. Attach the canon file to the message or paste its full text.
4. Send the prompt as your first message.
5. Describe your situation in plain words as your second message. Sample messages are given in Appendix I of the book.

Without the canon the assistant will not start and will ask for it: this is by design.

## Versions

Canon v1.0: unchanged since the book (edition 1.1, 18 October 2026) and unchanged through every round of the experiment. Prompt v1.5-c: the final round of the E5 optimisation (October 2026), current version. Prompt v1.1: the version printed in the book (edition 1.1; tested in Appendix J), kept for reference. Updates appear here under a new version number; each file states its version on its first line.

## Experiment

**E5, a blind test of the operating prompt.** Same AI, same ten small-business crises, same 60 blind reviews. On its own, the judge flagged more than 100 invented facts in its answers. With the canon and the operating prompt: one, and that one was copied from an example inside the prompt. (Each answer was reviewed twice, once in each order, so both sides are counted over the same 60 reviews; every flag is listed in [`derived/invented_facts_round5.csv`](experiments/E5-blind-test-2026-10/derived/invented_facts_round5.csv).) Seven answers in ten carried something made up without the prompt; with it, one in 120. The weakest answer with the prompt (80 out of 100) beat the best answer without it (76).

Check every number yourself. The full record (scenarios and answer key, every prompt version tested, all 240 answers, all 600 blind judge records, scripts, figures and limits) is archived on Zenodo with a permanent DOI: [10.5281/zenodo.23964934](https://doi.org/10.5281/zenodo.23964934), also on [Hugging Face](https://huggingface.co/datasets/SteerDontGuess/E5-jirgenson-model-blind-test) and [Kaggle](https://www.kaggle.com/datasets/martinjirgenson/e5-blind-test-jirgenson-model-ai-prompt). A copy without the bulky input packs is in `experiments/E5-blind-test-2026-10/`; start with `STUDY.md` there. The results above are for v1.5-c, the prompt file in this folder. The book's printed prompt v1.1 corresponds to the tested version v1.3-c (three small differences, listed in `STUDY.md`), which scored within two points of v1.5-c on the total (87.0 against 88.8 in the same round) but still left an invented fact in one answer in five (20 % against 0.8 %).

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23964934.svg)](https://doi.org/10.5281/zenodo.23964934)

## Licence

CC BY-ND 4.0, see `LICENSE`. The experiment folder has its own licence file (`experiments/E5-blind-test-2026-10/LICENSE.md`: data and documentation CC BY 4.0, scripts MIT, canon and prompts CC BY-ND 4.0). © Martin Jirgenson, 2026. This is not financial, legal or investment advice.
