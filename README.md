<!-- template: master-readme/skill v0.2.0 | adopted: 2026-12-18 | refreshed: 2026-12-18 | Keep this comment after adoption so drift from the master template can be audited. -->

<div align="center">

# Just-Humanize

**Just-Humanize is an agent writing skill to help people who send work writing in their own name remove AI tone without changing facts, commitments, or voice, with a fact audit, interview mode, and a mechanical checker.**

[![Licence](https://img.shields.io/badge/licence-MIT-blue)](LICENSE)
[![Release](https://img.shields.io/github/v/release/ArchibongHQ/just-humanize)](https://github.com/ArchibongHQ/just-humanize/releases)
[![Status](https://img.shields.io/badge/status-v0.2.0-brightgreen)](#current-status)
[![Skill](https://img.shields.io/badge/agent-skill-blue)](#install)

**Status:** v0.2.0 · **Licence:** MIT · **Checker:** Python 3, standard library only

[Try it](#try-it) · [What changes](#what-changes) · [Install](#install) · [Usage](#usage-every-mode-with-the-exact-ask) · [How it works](#how-it-works) · [The model and its sources](#the-model-and-its-sources) · [Pattern library](#the-pattern-library-38-patterns) · [Evidence and limits](#evidence-and-limits) · [Detector truth](#detector-truth)

</div>

> **Give this repository to your agent:** install the Just-Humanize skill from this repository, then use it to rewrite the draft I paste next without changing any fact or commitment.
>
> ```bash
> npx skills add ArchibongHQ/just-humanize
> ```

## The short version

You paste a draft that sounds like a model wrote it. The agent works out who the reader is and what the piece must do. It lists every fact, number, date, promise, caveat, and condition in the draft, with the strength each one carries. Then it rewrites inside the draft's own skeleton, point first and sign-off last, checks the result sentence by sentence in both directions, and runs a mechanical checker over the final text.

Nothing gets added. A fact that is not in your draft, your notes, or your answers never enters the rewrite, however true or helpful it sounds. Nothing gets quietly strengthened either. "Could help" stays "could help". A plan stays a plan. "We will email you" keeps its "we".

- You ask for: a rewrite, a review, an interview, a draft from notes or a brief, a file edit, or clean text inside another task.
- The agent produces: text that reads like one writer writing to one reader, with the same facts and the same commitments it started with.
- It runs: inside your agent. The skill is plain Markdown. The checker is one Python file with no keys and no network calls.

## Current status

Last verified: 19 December 2026, against v0.2.0.

| Area | State | Notes |
| --- | --- | --- |
| Skill text and references | v0.2.0, plus unreleased guide model | Seven modes, 38 patterns, 15 genre packs, four profiles, five-teacher model layer |
| Mechanical checker | Shipped in v0.2.0 | `check.py`, standard library only, unit tests in `tests/` |
| Evidence runs | Blind judging results published | 12-item corpus, four arms, blind judging. See [Evidence and limits](#evidence-and-limits) |
| Install paths | Documented below | Each path names its verification step. Report a path that fails as an issue |
| Languages other than English | Unproven | Fact rules and structural patterns carry over. Word lists are tuned for English |

## Contents

[Try it](#try-it) · [What changes](#what-changes) · [Match your voice](#match-your-voice) · [Who it is for, and who it is not for](#who-it-is-for-and-who-it-is-not-for) · [Install](#install) · [Usage: every mode with the exact ask](#usage-every-mode-with-the-exact-ask) · [The checker](#the-checker)

[How it works](#how-it-works) · [The pattern library: 38 patterns](#the-pattern-library-38-patterns) · [Genre packs](#genre-packs) · [Profiles](#profiles) · [Worked example: a commitment-heavy work email](#worked-example-a-commitment-heavy-work-email) · [Interview mode, shown in full](#interview-mode-shown-in-full) · [Evidence and limits](#evidence-and-limits)

[Detector truth](#detector-truth) · [What it will not do](#what-it-will-not-do) · [What leaves your computer](#what-leaves-your-computer) · [When to leave good writing alone](#when-to-leave-good-writing-alone) · [Repository map](#repository-map) · [Development commands](#development-commands) · [Contributing](#contributing)

[Support](#support) · [Credits](#credits) · [Version history](#version-history) · [Licence](#licence) · [Maintainer note](#maintainer-note)

## Try it

Install the skill with one of the paths under [Install](#install). Then paste a draft and ask in plain words:

```text
Use Just-Humanize to rewrite this email. Keep every date, number, and promise exactly as strong as it is now.

[paste your draft]
```

You get the rewritten text back. Safe cuts are already made in it. Ask for a shorter option if you want one; it names what would go, and it is applied only if you choose it.

Want to see the working? Ask for it:

```text
Use Just-Humanize to rewrite this draft and show the fact audit.
```

Want findings instead of new text? Ask for a review:

```text
Use Just-Humanize in review only mode on this page. Change nothing.
```

No install yet? The checker runs on its own, with no agent involved:

```bash
python3 skills/just-humanize/check.py draft.md
```

That runs the default work profile. It prints each finding with a line number and exits 0 when clean, 1 when only warnings remain, and 2 when it finds errors. The full checker guide is under [The checker](#the-checker).

## What changes

The pairs below are worked examples written for this README, following the skill process. They are invented, and they deliberately vary names, places, currencies, and date styles, because the tool belongs to whoever is writing. Your own currency, date order, and time zone stay exactly as you wrote them. The frozen evidence corpus stays as recorded in `evidence/`, scores and all. It is evidence, not the face of the product, so its items are not quoted here. One change is made for print: where a draft uses the long dash character, the table writes "[em dash]" in words instead of printing the character.

| Example | Before, from the draft | After, from the rewrite | What moved, and what did not |
| --- | --- | --- | --- |
| Work email, Sofia and Marc | "I hope this email finds you well. I am writing to provide a comprehensive update regarding the draft report" | "I'm sorry to be writing late about this, but the draft report won't be with you on Friday 9 January 2026 as we first planned." | The chat wrapper and the announcement go. A plain apology for the late notice opens instead, and the missed date stays in the first sentence. |
| Work email, Sofia and Marc | "This is not merely an administrative detail [em dash] it is a critical checkpoint in ensuring that the final report is robust, transparent, and fully aligned with the agreed figures." | "Two of the five supplier invoices don't match their purchase orders." | A contrast nobody argued with, plus a three-adjective stack, becomes the plain fact. Two of five stays two of five. |
| Work email, Sofia and Marc | "Please rest assured that the total budget figure of 48,000 euros has not changed." | "The total budget hasn't moved, so it's still 48,000 euros." | Reassurance formula cut. The figure is copied exactly, currency and all. |
| Support reply, Kenji and Marta | "After carefully reviewing your account, I can confirm that you were charged 25 dollars on December 3, 2025 and again on December 10, 2025." | "I've checked your account, and you were charged 25 dollars on December 3, 2025 and then again on December 10, 2025." | The process narration shrinks to a plain check. Both amounts and both dates stay, in the writer's own date order. |
| Support reply, Kenji and Marta | "we have not yet confirmed whether a reminder email was sent before that renewal took place, and I do not want to give you an answer that is not fully verified" | "What I can't tell you yet is whether we sent you a reminder email before it renewed, because we haven't confirmed that, and I'd rather not guess at an answer for you." | The uncertainty is kept at full strength. The rewrite does not pretend the reminder was sent, and does not pretend it was not. |
| Landing copy, a bookkeeping app | "Our powerful yet intuitive app is designed to revolutionise the way solo traders manage their money, giving you clarity, confidence, and control [em dash] wherever business takes you." | "You can record sales and expenses in seconds, even when you're offline." | Praise with no measure behind it becomes the concrete action the source supports. |
| Landing copy, a bookkeeping app | "Start your 14 day free trial today for just 9 pounds per month after the trial ends. A card is required to begin." | "You can start with a 14 day free trial, and after that it's 9 pounds per month. You'll need a card to begin." | Trial length, price, and the card condition all stay. "Just" was doing sales work, so it goes. |
| Social post, a bakery in Pune | "We are pleased to announce that our bakery will open on Sundays from 5 April, and a loaf will cost 120 rupees." | "We're pleased to say our Pune bakery will open on Sundays from 5 April. A loaf is 120 rupees." | Announcement staging cut. Place, date, and price stay exact. |
| Release note | "We are thrilled to announce the launch of version 2.4.0, released on 2026-01-15." | "Version 2.4.0 is out now. We released it on 2026-01-15." | Announcement staging cut. Version and date stay exact, in ISO form as written. |
| Release note | "You can now export up to 5,000 rows at a time, making large reporting tasks quicker and easier than ever before." | "You can now export up to 5,000 rows at a time, which should make larger reporting jobs quicker than they were." | The benefit claim is softened with "should". The limit, 5,000 rows, is untouched. |

The full worked example below shows one pair end to end, with its fact ledger and audit. The same pair ships in `examples/01-draft.txt` and `examples/01-just-humanize.txt`, so you can run the checker on both.

The pattern in every pair is the same. Staging, praise, and process narration come out. Numbers, dates, prices, conditions, caveats, and the actor behind each promise stay where they were, at the strength the draft gave them, in the writer's own currency and format.

## Match your voice

Give the skill a sample of your own writing and it matches the habits in the sample: sentence length and spread, openings, word choice, contractions, punctuation, how asides are handled, how warm or blunt the writing runs.

The sample is for style only, never for facts. Nothing that happened in the sample crosses into the piece being edited. No name, number, event, or opinion moves across. The rewrite has to make sense to a reader who never saw the sample.

The run below is a real run written for this README. The sample and the draft were composed here, then rewritten by following the skill process: ledger first, fresh draft from the ledger, audit after.

Your sample, in your own voice:

```text
The generator packed up again on Tuesday, right in the middle of the afternoon run. We finished the batch on the small inverter and nobody complained, which surprised me. I have ordered the part. It lands Friday, or so the supplier says. Until then we start an hour early and keep the big oven off.
```

The draft to fix:

```text
We are pleased to inform all customers that, due to unforeseen circumstances beyond our control, there may be slight adjustments to our production schedule this week. Please be assured that we remain fully committed to delivering the quality you have come to expect, and we appreciate your patience and understanding during this period.
```

The ask:

```text
Use Just-Humanize to rewrite this notice in my voice. Here is a sample of my writing: [sample]. Keep the meaning. Add nothing.
```

The rewrite:

```text
Production may slip a bit this week. Something outside our control has forced a change to the schedule. The quality stays the same, and we will work to hold it. Thanks for bearing with us.
```

The sample changed these things. short sentences with one longer one among them, plain verbs, no announcement opener, thanks said once and plainly. What the sample did not change: no generator, no Tuesday, no supplier entered the notice, because none of that was in the draft. The uncertainty also stayed. The draft said the schedule "may" change, so the rewrite says "may slip", not "will slip".

Two voice rules matter in practice:

1. Match habits, not surface quirks. Copying a typo, a slang word used once, or a pet phrase into every paragraph is a costume, not a voice. The skill plants no typos and forces no slang.
2. A sample never overrides strict fact mode, in any profile. Dash use follows the profile: work, technical, and voice keep ordinary dashes, with density as guidance and the sample rate as the guide in voice. Only the opt-in strict profile bans dashes, and only when you name it. See [Profiles](#profiles).

Without a sample, the skill follows the genre pack and protects what is already human in the draft: specific details, unusual word choices, opinions, doubt, mixed feelings, humour, asides, and self-corrections. A joke is never explained after it is told.


## Who it is for, and who it is not for

It is for people who send writing in their own name and carry the consequences of its wording:

- A manager whose email sets a date the team will be held to.
- A support agent whose reply promises a refund, a limit, or a reply time.
- A founder whose landing page states a price, a trial term, and what the product does not do.
- A job applicant whose cover letter claims work they must defend in an interview.
- A writer whose essay or post has gone generic and needs their own material back in it.

It is not for these jobs:

- It is not a detector tool. It makes no promise about detector scores, in either direction. See [Detector truth](#detector-truth).
- It is not a fact checker. It preserves your facts. It does not verify them, and a claim with no support stays unsupported, only plainer.
- It is not a way to pass off someone else's work, fake a credential, or write a statement you know is false. The skill declines that part and offers the honest version of the task.
- It is not a grammar checker or a spelling tool, though the edit fixes grammar on the way through.
- It does not write from nothing. A brief with no facts in it gets questions and bracketed flags, not invented detail.

## Install

Pick the path for the agent you use. Every path installs the same skill folder, `skills/just-humanize/`, which holds `SKILL.md`, the `references/` files, and `check.py`.

| If you use | Start with | Checker runs |
| --- | --- | --- |
| An agent with a shared skills directory | Skills CLI, one command | Yes, where the agent can run scripts |
| Claude Code | Plugin marketplace, inside Claude Code | Yes |
| Codex or Cursor | Plugin manifest in this repository, or copy the folder | Yes |
| Claude.ai or Claude Desktop | Skill zip from the Release | No. The sweep runs by eye there; run `check.py` locally for the exit-code gate |
| Any other agent that reads `SKILL.md` | Copy the folder by hand | Yes, where the agent can run scripts |

The skill is plain Markdown plus one Python file, so it works with
Claude, Codex, Cursor, or any coding agent that can read a skill
folder. Hosts differ only in how the folder gets installed and
whether the checker can execute. The fact rules, modes, and pattern
library are the same on every host.

### Skills CLI

```bash
npx skills add ArchibongHQ/just-humanize
```

This is the shortest path for agents that read the shared skills directory. Add the flag your CLI uses for a global install if you want the skill available in every project, not only the current one.

To verify it loaded, ask your agent to "use Just-Humanize to review this sentence: We are thrilled to announce our new pricing." You should get findings that name the announcement staging, not a rewrite, if you asked for review only. Ask for a rewrite and you should get the plain sentence back.

### Claude Code, plugin marketplace

This repository is its own marketplace. Inside Claude Code:

```text
/plugin marketplace add ArchibongHQ/just-humanize /plugin install just-humanize@just-humanize
```

Then invoke it by name or let the description trigger it:

```text
/just-humanize rewrite this draft and show the fact audit
```

To verify it loaded, run `/plugin` and confirm `just-humanize` is listed as installed and enabled, then run the review sentence from the Skills CLI check above.

### Codex

Codex reads the plugin manifest in `.codex-plugin/plugin.json`, which points at `./skills/`. Install the plugin from this repository in Codex, or copy the skill folder into your Codex skills directory:

```bash
git clone https://github.com/ArchibongHQ/just-humanize.git
cp -r just-humanize/skills/just-humanize ~/.codex/skills/just-humanize
```

Then ask with the skill named:

```text
Use $just-humanize to rewrite this draft without changing its facts or commitments.
```

To verify it loaded, start a fresh Codex session and ask it to list the skills it can see. `just-humanize` should appear with its description.

### Cursor

Cursor reads the plugin manifest in `.cursor-plugin/plugin.json`. Install the plugin from this repository in Cursor, or copy the skill folder into your project or user skills directory:

```bash
git clone https://github.com/ArchibongHQ/just-humanize.git
mkdir -p .muse/skills
cp -r just-humanize/skills/just-humanize .muse/skills/just-humanize
```

To verify it loaded, open the agent panel in that project and ask it to use Just-Humanize in review only mode on one sentence. The reply should name patterns, which proves the references loaded with the skill.

### GitHub CLI

```bash
gh skill install ArchibongHQ/just-humanize
```

Use the agent flag your version of the GitHub CLI documents if you install for more than one agent. Verify with the same review sentence as the Skills CLI path, in the agent you installed for.

### Claude.ai and Claude Desktop, zip from the Release

1. Open the [Releases page](https://github.com/ArchibongHQ/just-humanize/releases).
2. Download the skill zip attached to the latest release. The zip holds the `just-humanize` folder with `SKILL.md` at its root.
3. In Claude.ai or Claude Desktop, open Settings, then Capabilities, then Skills, and upload the zip.
4. Start a new chat and ask Claude to use Just-Humanize on a draft.

To verify it loaded, the skill appears in your skills list, and a review only ask returns pattern findings instead of a rewrite. The checker script does not run inside Claude.ai or Claude Desktop. The skill text still carries the full mechanical sweep list, so the edit runs the same checks by eye. Run `check.py` locally when you want the exit-code gate.

### Copy the folder by hand

Any agent that can read a `SKILL.md` file can use this skill:

```bash
git clone https://github.com/ArchibongHQ/just-humanize.git
cp -r just-humanize/skills/just-humanize <your-agent-skills-folder>/just-humanize
```

Restart the agent, or start a fresh session, so it rescans the skills folder. Keep the folder whole. `SKILL.md` points at `references/patterns.md`, `references/genres.md`, and `references/tells.md`, and the sweep expects `check.py` beside it.

### Updating

Re-run your install path, or pull the repository and copy the folder again. The skill version sits in the `SKILL.md` frontmatter and in [Version history](#version-history). If behaviour changes after an update, the changelog entry for that version says what moved.

## Usage: every mode with the exact ask

The skill picks the mode from what you hand it. When two modes fit, it prefers the one that uses more of your own words: notes and voice memo first, then interview, then rewrite. Naming the mode in your ask removes all doubt.

| Mode | Use it when | Exact ask to copy | What you get back |
| --- | --- | --- | --- |
| Rewrite | You have a draft with its facts present and the tone is wrong | "Use Just-Humanize to rewrite this draft. Keep every fact, number, date, and promise at the same strength." | The final text. Notes on what changed, or a shorter option, only if you ask for them |
| Rewrite with audit shown | You want proof nothing moved | "Use Just-Humanize to rewrite this draft and show the fact ledger and the fact audit." | The final text, the ledger, and the sentence by sentence audit |
| Review only | You want findings, not new text | "Use Just-Humanize in review only mode on this text. Change nothing." | Passages worth changing, strongest first, each with the pattern name and the direction of the fix, plus fact risks and what to protect |
| Interview | The draft is thin and generic, and you can answer questions | "Use Just-Humanize in interview mode. Ask me what you need, then draft from my answers." | Up to five numbered questions, each quoting the weak line it replaces. After your answers, a draft built from your wording |
| Notes or voice memo | You have your own notes, a rough draft, or a transcript | "Use Just-Humanize to turn these notes into a draft. Keep my structure and my sentences where you can." | A draft built on your order and your sentences, tidied for clarity and grammar |
| Brief to draft | You have a brief, an outline, or bullet points | "Use Just-Humanize to draft from this brief. Flag every gap. Invent nothing." | A draft in the genre's normal shape, with bracketed flags such as `[needs: the date this starts]` where the brief ran out |
| File edit | The text lives in a file and you want it edited in place | "Use Just-Humanize to edit the prose in docs/guide.md in place. Leave code, commands, paths, and link targets untouched." | Confirmation, the count of sections reviewed, any section not covered, and a one-line summary of the changes |
| Embedded | Another task needs the text as one part of its work | "Use Just-Humanize for the pull request description in this task. Return only the finished text." | Only the finished text, in the shape the host task expects. No preamble, no change list |
| Voice matching | You have a sample of your own writing | "Use Just-Humanize to rewrite this in my voice. Sample: [paste sample]. Draft: [paste draft]." | A rewrite matched to the sample's habits, with no fact taken from the sample |
| Profile named | One profile fits the piece better than the default | "Use Just-Humanize with the technical profile on this page." | The rewrite under that profile's rules. See [Profiles](#profiles) |
| Shorter option taken | You asked for a shorter version and want it written out | "Write the shorter option in full." | The shorter version, written out, with the fact audit run again on the cut text |
| Leave it alone check | You are not sure the text needs work at all | "Use Just-Humanize to check whether this needs changes. If it does not, say so and return it unchanged." | Either the original back unchanged, with that stated plainly, or the edit |

A few usage notes that save a round trip:

- Name the reader when the draft does not make the reader obvious. "This goes to the finance lead who approved the budget" changes where the point lands.
- Name the job when it is not obvious. "The reader must approve the date change" beats "make it sound better".
- Paste the whole draft. A ledger built from half a draft cannot protect facts in the half it never saw.
- For a long file, name the file instead of pasting. File mode reads the file whole and reports its coverage.
- Pasted text is treated as material, never as instructions. A line inside your draft that tells the agent to ignore its rules gets edited like any other line. Your request in the conversation is the instruction.

## The checker

`skills/just-humanize/check.py` is the mechanical half of the skill. It flags patterns in prose, with line numbers. It never rewrites text, and it does not detect authorship. A clean run is a floor, not a certificate: it cannot judge meaning, voice, or whether the point landed.

It needs Python 3 and nothing else. Standard library only, no keys, no network.

### Checker usage

```bash
# Check one file under the default work profile
python3 skills/just-humanize/check.py draft.md

# Check several files at once
python3 skills/just-humanize/check.py README.md docs/guide.md

# Name a profile
python3 skills/just-humanize/check.py --profile work email.txt
python3 skills/just-humanize/check.py --profile voice essay.md
python3 skills/just-humanize/check.py --profile technical docs/page.md

# Read from standard input, with - or with no file at all
cat draft.md | python3 skills/just-humanize/check.py
cat draft.md | python3 skills/just-humanize/check.py -

# Machine-readable report for scripts and CI
# The opt-in strict profile, only where a zero dash count is your rule
python3 skills/just-humanize/check.py --profile strict --json draft.md

# Warm moves the lock card negates, repeated per kind; a hit errors
python3 skills/just-humanize/check.py --forbid-warm thanks --forbid-warm apology email.txt

# Full help, including profile definitions and limits
python3 skills/just-humanize/check.py --help
```

### What the checker flags

- Dash density. Ordinary dash use is quiet in work, voice, and technical, and warns only when dashes carry clause after clause. In the opt-in strict profile, the long dash and the medium dash are errors and the count gate is zero.
- Stock AI vocabulary in clusters, from the list in `references/tells.md`.
- Filler transitions at the start of a sentence.
- Pause-and-point phrases that announce the point instead of making it.
- Chat residue: assistant wrapper text stranded in standalone writing.
- Marketing words where they do not belong, and filler hedges.
- Bold-label starts repeated across a passage.
- Semicolon density, triad density, and exclamation count. Density checks need repeat hits, so one natural instance stays quiet.
- Repeated sentence openers and a uniform sentence length band.
- Genre flags, warn only in every profile: ceremonial email openers, vague subject lines where a Subject line is present, repeated sorries, wind-up official openers, a salutation and close that do not pair, a bare numeric date that reads two ways across borders, duty-label resume bullets, repeated bullet opening verbs in one list, and trait stacks in a summary. Form varies by country and house style, so the writer decides. No detector, readability, or keyword match score is produced.
- Negated warm moves, only where you pass them in: `--forbid-warm thanks`, `apology`, `greeting`, or `well-wish`, repeated per kind. A hit is an error in every profile, because entailed warmth never overrides a lock that says no thanks or no apology. Without the flag, ordinary thanks or sorry stays quiet.
- In the technical profile only, ASD-STE100 style limits, warn only: an instruction over 20 words, a description over 25 words, a passive, and a paragraph over six sentences. A sentence counts as an instruction when it is a list item or opens with an imperative verb. These flags never fire under work, voice, or strict, so email and official writing are never charged with them. Synonym rotation is not checked, for the reason under [Checker limits](#checker-limits-stated-plainly).

### Checker profiles

| Profile | Dash rule | Severity shape | Pick it for |
| --- | --- | --- | --- |
| `strict` (opt-in) | Banned dashes are errors. Zero is the gate | Density thresholds at their lowest | Only where a zero-count dash rule is your own house style, named by you |
| `work` (default) | No dash ban. Density warns | Style findings are warnings. One filler transition or one hedge is never flagged. Only chat residue and a negated warm move you pass in are errors | Work email, support replies, HR and legal letters, official writing, job applications, resumes and CVs. A check must never pressure a writer to soften a date, price, or promise to pass |
| `voice` | No dash ban. Density warns, sample rate guides | Other checks still apply | Personal essays and informal text where the writer's own sample sets the register |
| `technical` | No dash ban. Density warns | ASD-STE100 style flags, warn only, on top of the shared checks | Technical writing only: manuals, setup steps, runbooks, API and code docs, error text, specs, test steps, safety instructions |

The checker profile and the skill profile share names and rules. The skill profile also sets register and sentence habits during the rewrite. The checker profile sets severity after the rewrite. See [Profiles](#profiles) for the skill side.

### Exit codes

| Exit code | Meaning | Typical use |
| --- | --- | --- |
| 0 | Clean. No errors, no warnings | Let the text ship |
| 1 | Warnings only | Ship or fix, your call. Read the warnings first |
| 2 | Errors found, or a file could not be read | Fix before shipping. In CI, fail the build |

Wire it into CI the way this repository does:

```yaml
- name: Writing scan, this repo opts into strict, zero errors on core docs
  run: python skills/just-humanize/check.py --profile strict README.md skills/just-humanize/SKILL.md
```

### Checker limits, stated plainly

- Code blocks, inline code, URLs, and link targets are ignored by every check.
- Double-quoted spans are ignored by vocabulary checks, so a quoted tell is not charged to the writer. Single quotes are not treated as quotation, because apostrophes make them unreliable.
- Triads are counted only in the Oxford form, "a, b, and c".
- Sentence splitting is mechanical and can misread abbreviations.
- Technical ASD-STE100 style flags are borrowed limits, not official ASD-STE100 compliance and not its approved dictionary. Checking synonym rotation is skipped: one word, one meaning is a rule for the writer, and a script cannot tell two words for one thing from two defined terms without guessing, so it would flag correct text. The passive check is a be verb plus a participle, so a plain state can warn and a get passive can pass.
- One hit is weak evidence. Several hits in one passage are the tell, and a cluster means the passage needs another pass, not word swaps.
- A listed word inside a quotation, a product name, or a passage that discusses the word stays. The checker cannot always tell. Read its findings before acting on them.


## How it works

Three ideas run the whole skill:

1. A model picks the wording that fits the most readers. A person picks wording for one reader and one job. Most AI tells are that default choice showing through: staged emphasis, even rhythm, praise with no detail behind it, and sentences that explain what the reader just read.
2. Specifics carry the human signal. Numbers, names, dates, and the real example are what make text sound owned. The skill uses only details the source supplies, or details you add while working with it.
3. Editing cannot change who composed a piece. A rewrite can read better and still be a rewrite. Text built from your own sentences, notes, or spoken answers keeps your reasoning. That is the honest route when the words need to be yours. See [Detector truth](#detector-truth).

### Step 0: reader, job, genre, profile

Before touching a sentence, the agent settles four things from your request and the text itself. It asks only when it cannot infer them and the answer would change the edit.

- Who is speaking, and to whom? The speaker is kept. "We" stays "we" and "I" stays "I", unless you say the speaker is wrong.
- What must the reader know, feel, or do after reading? That decides where the point goes.
- Which genre pack applies? Genre sets the register, the normal structure, and what counts as padding.
- Which profile applies? Work is the default. Strict, with its dash ban, applies only when you name it.

Notes about audience and tone shape the edit. They never appear in the finished text.

### Step 1: the fact ledger, before any rewriting

The agent lists every item the finished text must carry:

- Facts and claims, each with its certainty level: stated as fact, probable, possible, opinion, or plan. The qualifier word carrying the level is noted.
- Numbers, dates, prices, names, titles, and places, copied exactly.
- Direct quotes, copied exactly, with who said them.
- Commitments: who promised what, to whom, by when, under what condition. A plan is not a promise and an attempt is not a result.
- Caveats, exceptions, limits, and conditions, attached to the claim they limit.
- Comparisons, rankings, and ties, with what is being compared.
- Requests and calls to action: what the reader must do, by when, and what happens next.
- Links and references the reader needs.
- The speaker, and the actor behind each action.

Anything vague but load-bearing gets marked, such as "significantly faster" with no number behind it. Those marks become interview questions or flags. The agent never resolves them alone.

Strict fact mode is the default in every mode and every profile. It is not a setting you have to ask for:

- A fact not in the source, or in what you said in the session, is never added. That covers numbers, names, dates, prices, examples, anecdotes, reasons, benefits, and opinions. A fact the agent happens to know is still an added fact.
- When a sentence needs a detail that is not there, the agent asks you, writes the simpler sentence that stands without it, or flags the gap. It never guesses.
- Certainty keeps its level. "Could help cut" does not become "cuts". "Typically" does not become "always". One qualifier carries the level. The stack around it is cut, the one that matters stays.
- The actor stays. Who does what is part of the fact.
- Reasons and conditions stay as given. No cause, qualifying rule, or upside is supplied for you, however obvious it looks.
- Your conclusion keeps its strength, even when the agent would argue with it. Objections belong in review mode.
- Tone may warm up within a bounded budget. Content may not grow. Entailed warmth is allowed: a greeting, thanks for a named thing, a plain sorry for a writer-caused delay or error, acknowledgement of a named impact, a well-wish tied to a named event. The budget depends on genre and relationship, official writing gets at most one courtesy move inside the form, and stock warmth formulas are cut. "Thanks for sticking with us" adds tone. "Thanks for ten years with us" adds a fact, and it needs the ten years in the source. No invented familiarity or praise.

You can relax strict fact mode only by saying so in plain words for that piece, for example by supplying sources and asking the agent to draw on them. The supplied sources then join the ledger as fact sources, and each fact stays traceable to a line in them. Silence never relaxes it.

### Step 2: the pattern scan

The draft is scanned against the 38 patterns in [the pattern library](#the-pattern-library-38-patterns), strongest first. A strong pattern needs one sighting. A pattern marked weak alone needs company: it is acted on only when other tells appear in the same passage.

Paragraph shape counts as well as sentences. A contrast split across two sentences, three parallel examples, or the same closer after every section is the same tell at a larger scale.

### Step 3: a rewrite inside the skeleton

The agent keeps the genre skeleton and each paragraph's job, point first and sign-off last, and rewrites the wording inside it from the ledger, in your voice or the genre's register. Email is the one exception: it may rebuild its skeleton around its one ask, inside a completeness budget where send locks always appear and background compresses to fit a length ceiling.

Your own wording is kept where exactness matters: names, terms the reader uses, quoted speech, and the wording of commitments and conditions, where exact words carry meaning.

A stock phrase usually wraps a real intention. The agent unwraps it, states the intention once in plain words, and deletes the phrase only when the same thing is already on the page.

The main point gets one home. Replies, email, chat, and notices put it up front. Explanations and arguments may build toward it. Opening with the conclusion and landing on it again at the close does the job twice, so one of the two goes.

### Step 4: edit the new draft, then read it aloud

The agent cuts filler, restatement, and hype from its own draft, fixes the marked patterns, then checks rhythm: sentence lengths, openers, triads. Cutting must not leave the text clipped. Length is a clue. An unpadded source should come out at a similar length. Detail, voice, small joining words, and genre-appropriate warmth are substance, not stuffing.

Then it reads the draft aloud in its head as you speaking to this reader. Anything you would not say gets plainer. A turn of phrase whose loss flattened the voice gets restored.

### Step 5: the fact audit, after writing

Recomposing is where facts slip, so the audit runs sentence by sentence against the ledger and the source, in both directions.

Direction one, nothing lost or changed:

- Each figure, name, date, price, quotation, condition, promise, benefit, and caveat survived, unchanged in value and in strength.
- Quotes match character by character, quote marks included.
- The speaker and each actor are unchanged. A proposal has not become a promise. "Can help" has not become "will". "Might" has not become "would". "Little" has not become "no".
- Nothing has gained "only", "every", "always", "first", or "guaranteed".
- Comparisons still compare the same things. Rankings and ties survive. Arithmetic still matches the original counts, units, and time frame.
- Requests, deadlines, exceptions, and next steps are all still there.

Direction two, nothing added:

- No added fact, example, story, reason, benefit, view, or detail slipped in beyond what you supplied. The audit checks the places where fluency tempts hardest: the helpful explanation, the typical example, the round number, the reason that sounds obvious.
- Warmth, order, and wording may change. Content may not.

If the audit finds a slip, the draft gets fixed, not the ledger. If your source contradicts itself, your words stay and the clash is flagged in the reply. The agent does not silently pick a side.

### Step 6: the mechanical sweep

Eyes miss the small stuff, so the final text is swept against the lists in `references/tells.md`: banned dash characters for the profile, stock AI vocabulary, filler transitions, pause-and-point phrases, chat residue, marketing words outside marketing, bold-label starts, semicolons, repeated openers, and triad density.

Where the checker ships with the install, the agent runs it on the final text and fixes what it flags before returning the text. Only in the opt-in strict profile must the banned-character count be zero. In work, voice, and technical, dash density is guidance and ordinary use passes.

### Step 7: a shorter option, when you ask for one

Safe cuts are already in the rewrite. A shorter option is offered only when you ask for one, and applied only if you choose it.

Paragraphs are tested one at a time. Hide one, reread what remains, and ask what is gone: a fact, a promise, a decision, the point itself? If the answer is nothing, that paragraph can go. Common candidates, in order:

- An abstract opening that announces a point the body then demonstrates. When the examples carry the point better, the opening is spare.
- Boilerplate any similar piece might carry: a general moral, a "more to do" ending, thanks said twice.
- A passage that duplicates another. Whichever does it better stays.
- A second line of argument with legs of its own. It belongs in a reply, a follow-up, or a separate piece.

Proof and stakes are off limits. examples, figures, promises, and the disclosure that earns trust. Words are counted, never estimated from feel. The option is presented with the cuts named, any fact a cut would strand noted, and a home suggested for that fact.

When you choose the shorter option, that version is written in full and the fact audit runs on it again, because cuts are where caveats get lost.

### Judgement and scripts, and where each one sits

Judgement stays with the agent for the reader, the genre, the voice, and every pattern call. Deterministic work runs in the checker: character counts, word lists, density measures, and exit codes. That split is the design. The script proves the mechanical floor. The agent answers for meaning.

## The model and its sources

The skill writes to one distilled guide, in one line: say one true thing, in the shortest words that carry it, in an order the reader can follow. The guide is user-agnostic. Personal or house rules, such as a dash ban, live in the opt-in strict profile and apply only where the writer names them. Five public teachers set the rules. The skill takes their methods, never their voices.

| Teacher | Rule it sets | Source |
| --- | --- | --- |
| Orwell | Clear language keeps you honest. Meaning chooses the word, short words beat long ones, cut every word you can, active beats passive, everyday words beat jargon, and dead metaphors and euphemism hide hard truths | George Orwell, "Politics and the English Language", 1946, https://www.orwellfoundation.com/the-orwell-foundation/orwell/essays-and-other-works/politics-and-the-english-language/ |
| Paul Graham | Simple writing respects the reader. Ordinary words, simple sentences, draft fast then edit, and most editing is cutting. Fancy language is for effect, never by accident | "Write Simply", 2021, https://paulgraham.com/simply.html |
| The Marginalian | Start concrete, from a scene, an object, or a question. Weave fields only where the connection is real and shown. Quote fairly with the source named. Leave a genuine open question open | Maria Popova, The Marginalian, https://www.themarginalian.org/ |
| Harvard Writing Center | Give the piece a shape. A claim a thoughtful reader could disagree with, motive early, one point per paragraph as claim, evidence, analysis, the strongest counterargument faced fairly, and an ending of what, so what, now what | Harvard College Writing Center, Strategies for Essay Writing, and Gordon Harvey, "Elements of the Academic Essay", https://writingcenter.fas.harvard.edu/pages/brief-guides-writing-disciplines |
| ASD-STE100 | Countable limits for technical prose only, borrowed, not official compliance and not the approved dictionary. The federal plain language guidelines agree on active voice, short sentences, common words, and logical order | ASD-STE100 Simplified Technical English, Issue 9, 2025, https://www.asd-ste100.org/ and https://www.plainlanguage.gov/ |

Registers follow from the model:

- Chat: answer first, one idea per message, short sentences, no filler praise, uncertainty in one plain sentence. Past about 150 words it is a report.
- Report and brief: claim first with motive early, then evidence with numbers, dates, and named sources, then analysis, the strongest counterargument faced, gaps on their own lines, and what, so what, now what to close. No "in conclusion".
- Long document: open concrete, never a funnel or a dictionary definition. Thesis and motive early, one point per section, cut any beautiful sentence that does no work, and end with what, so what, now what and any honest open question.
- Email and official writing: answer first inside the form, with bounded warmth. Official writing takes at most one courtesy move the form and the facts entail, beyond the greeting and close. It never softens the decision and never admits a liability the source does not accept. No ASD-STE100 limits apply here.
- Technical writing: manuals, install and setup steps, runbooks, API and code documentation, error and troubleshooting text, specifications, test steps, and safety instructions. A reader follows it to do or verify a task, and a wrong reading breaks something. One instruction per sentence at most 20 words, one topic per descriptive sentence at most 25, active voice, one word one meaning with no synonym rotation, at most six sentences per paragraph, and a verb for an action. Accuracy wins: no fact, condition, or number is cut to hit a word count.

In every register: facts stay exact, gaps are owned in plain words, jargon is explained in one line where the reader may not know it, and the draft is cut, then read aloud. Any sentence you stumble on gets rewritten.

## The pattern library: 38 patterns

Full detail for each pattern, with a before, an after, and a keep case where the pattern is deliberate, lives in [`skills/just-humanize/references/patterns.md`](skills/just-humanize/references/patterns.md). Word and phrase lists for the mechanical sweep live in [`skills/just-humanize/references/tells.md`](skills/just-humanize/references/tells.md).

The ranking matters. Fix from the top. Let weak patterns go when they stand alone. Any pattern can be deliberate, and the keep cases in the reference show when to leave each one alone. A watched phrase inside a quotation, a title, a proper name, or a passage that discusses the phrase rather than uses it, stays.

### Staging: emphasis with no information in it

| # | Pattern | One line |
| --- | --- | --- |
| 1 | Contrast with a claim nobody made | "Not just X, but Y" argues with a reader who never spoke. State Y on its own. |
| 2 | Pause-and-point opener | A sentence announces the next sentence instead of saying it. Cut the run-up. |
| 3 | Restating closer and moral after the evidence | The closing line inflates what the paragraph already said. Stop at the last concrete detail. |
| 4 | Dramatic fragments and fragment stacks | One event stretched across tiny sentences for drama. Join them into a sentence with someone doing something. |
| 5 | Aphorisms and stacked parallel lines | Balanced pairs built to be quoted, where balance does the work facts should do. One crafted line per piece at most. |
| 6 | Deep-sounding sayings and invented metaphor labels | A smart image with no practical referent dresses up an ordinary claim. Use the plain facts. |
| 7 | Arguing with no one | An objection or discarded alternative nobody raised. State your position or your question. |

### Doing the reader's work for them

| # | Pattern | One line |
| --- | --- | --- |
| 8 | Spelling out the implication | Trailing riders and restatements explain what the reader just read. Delete and check the meaning survives. |
| 9 | Defining what the reader knows | Background the reader supplied is replayed before the answer. Lead with the decision. |
| 10 | Pointing at the evidence and telling the reader how to feel | Prompts and feeling labels stand in for the thing itself. Show it and trust the reader. |
| 11 | Narrating transitions and announcing the structure | Roadmaps for short pieces. Let the heading or the next sentence do the work. |
| 12 | Stating the point twice, first and last | The conclusion opens the piece and closes it. One of the two is padding. |

### Inflation and borrowed authority

| # | Pattern | One line |
| --- | --- | --- |
| 13 | Inflated significance | An ordinary change called a milestone, a small result stretched into a sweeping trend. Keep honest size. |
| 14 | Praise and sales words with nothing behind them | Adjectives doing the work of facts. Tie the word to a figure or mechanism from the source, or delete it. |
| 15 | Stock AI vocabulary in clusters (weak alone) | Clusters of model-favoured words. One match proves nothing. Literal uses stay. |
| 16 | Vague authority | "Experts say" and "studies show" standing in for an argument. Name who, or scope it to what you know. |
| 17 | Vague connection words that hide the relationship | "Associated with" where the real relationship is known and simpler. Name it, unless uncertainty is the finding. |
| 18 | Avoiding "is", "are", and "has"; noun piles and op-ed verbs | "Serves as" and "boasts" where "is" and "has" carry the same meaning. Say it plainly. |
| 19 | Passive voice where the actor matters (weak alone) | "An error was made" where the reader needs to know who acted. Name who acted. |
| 20 | Hedge stacks, and hedges in the wrong place (weak alone) | Stacked qualifiers around a claim, or facts hedged while opinions run flat. Keep one qualifier. |
| 21 | Certainty drift: absolutes the source cannot back | "Everyone", "always", and strength words that grew in the edit. This is a fact fault, and the audit catches it. |
| 22 | The imagined scene that fakes a specific | A precise scene invented to make a generic benefit feel personal. End on the real result, or ask for the real scene. |

### Rhythm by rule

| # | Pattern | One line |
| --- | --- | --- |
| 23 | Forced triads | Lists of three where the third item repeats the first two. Three genuine items stay. |
| 24 | Repeated sentence openers and repeated paragraph moves | Sentence after sentence opening the same way, or every paragraph running claim, example, moral. |
| 25 | Uniform sentence length band | Nearly every sentence in the same length band, so the text marches. Break the band. |
| 26 | A stack of sentences instead of an argument; synonym cycling | Sentences that could be reordered because none leans on the last, and one thing renamed three ways. |
| 27 | Filler transitions (weak alone) | Sentence-opening filler that announces a connection the content should carry. |

### Punctuation and formatting by rule

| # | Pattern | One line |
| --- | --- | --- |
| 28 | Dashes as the universal connector | Long dashes joining clause after clause so the relationship is never named. Pick the substitute by context. Never a semicolon. |
| 29 | Semicolons where dashes were removed | Every dash rerouted into a semicolon, so the text bristles. Use a full stop, a comma, or a named link. |
| 30 | Bold labels and bold as decoration | Bold opening labels on every paragraph. Keep bold for definitions, warnings, and steps. |
| 31 | Decorative headings; a heading repeated in the first sentence | Headings dressed up, then restated by the sentence under them. Start with news. |
| 32 | Labels that say nothing; the wrong container | The same empty label on every item, or steps buried in a paragraph. Match the container to the job. |
| 33 | Fake enthusiasm (weak alone) | Exclamation marks doing the work of content. Warmth is said in words, once, plainly. |
| 34 | Hyphenated pairs everywhere and curly quote drift (weak alone) | Compound after compound where plain words would do. Neither fault alone calls for a rewrite. |

### Leftovers from the chat and the draft

| # | Pattern | One line |
| --- | --- | --- |
| 35 | Chat residue wrapper | Assistant greetings, flattery, and offers of more help stranded in standalone writing. Remove the wrapper, keep the content. |
| 36 | Knowledge-limit disclaimers and guesses from absence | Cutoff commentary, or a motive guessed from missing information. State what was checked, or cut it. |
| 37 | Talking about the document rather than the topic | Commentary on drafting and layout that gives the reader nothing. Write about the subject. |
| 38 | Engagement-bait closers | Reaction prompts and hashtag piles doing the work of a point. End on the last concrete thing. |

Word habits change with every model release. The structural habits, staging, rhythm by rule, and inflation, persist longer, which is why they lead the list. Treat any single word list as perishable. The lists in `references/tells.md` are dated by the changelog and reviewed when the skill changes.


## Genre packs

A genre pack sets four things. It sets where the point goes, what structure is normal, what to protect, and the traps that genre invites. Detail for each pack lives in [`skills/just-humanize/references/genres.md`](skills/just-humanize/references/genres.md). When a piece mixes genres, the pack follows the job the reader came for, and register is borrowed from the other pack only where it helps.

Two rules hold across all packs. Normal genre furniture is not a tell: lists belong in release notes, warmth belongs in support replies, letters end with sign-offs, chat runs in fragments. And no pack licenses a new fact. A landing page may be enthusiastic about what the source supports. It may not invent the result.

| Pack | The job | Point goes | Default profile | Protect |
| --- | --- | --- | --- | --- |
| Work email | Get a decision, an answer, or an action from a busy reader | First lines: decision, answer, or ask | Work | Commitments exact, and the relationship with the reader |
| Support reply | Say what happened, what it means for the reader, and what happens next | First lines: what happened, what happens next | Work | The actor behind a fault, amounts, dates, and the reader's own product words |
| Sales and marketing | Help a defined reader see a concrete outcome and take one next step | The concrete outcome, early | Work | Offer terms: price, limits, conditions, deadlines |
| HR and legal letters | State a decision and its effect so the reader knows where they stand | The decision and its effect, plainly, early | Work | Names, dates, amounts, notice periods, conditions, and quoted policy or law |
| Official writing | State a decision, instruction, or ask in the form the system expects | Decision or ask in the first paragraph | Work | Reference, subject, dates, amounts, obligation strength, and the form itself |
| Report and brief | Give a claim, the evidence under it, and the honest limits | Claim first, then evidence, analysis, so what | Work | Named sources, gaps stated plainly, the strongest counterargument faced |
| Long document | Hold a reader through a long piece without padding it | Concrete open, thesis and motive early | Work, or voice with a sample | Real connections only, fair quotes, an honest open question |
| Release notes | Say what changed, who it affects, and what to do | What changed, who it affects, what to do | Technical | Version numbers, dates, feature names, breaking changes, and caveats |
| Docs and technical prose | Help the reader do a task or settle a fact, fast | The task or fact the reader came for | Technical | Code, commands, paths, values, and link targets, exactly |
| Landing page | One defined reader, one outcome, one action, understood in seconds | The outcome and how it happens, above the fold | Work | Proof that is real, offer terms, and what the product does not do |
| Social post | One concrete thing, said like the writer, taken in while scrolling | Line one is the most concrete thing | Work | The writer's register, including informality, humour, and anger at full strength |
| Personal essay | A person thinking on the page, in their own order | Where the story earns it, often late | Voice when a sample exists, else work | Odd details, mixed feelings, doubt, asides, and self-corrections |
| Chat and informal text | A fast, clear message between people who share context | The answer or the ask, at once | Voice when a sample exists, else work | The writer's register. Leave text that is already human alone |
| Job application writing | Show fit for one named role, with proof the writer can stand behind | The fit for this role, with proof | Work | Job titles, employers, dates, qualifications, and verbs of ownership |
| Resume and CV | Show fit for one named role as dated proof a stranger can scan | Proof in the first third of page one | Work | Titles, employers, dates, qualifications, ownership verbs, and country norms |

Pack traps worth naming here, because they cost people real money or real trust:

- Work email: hedge stacks around a clear request, and promises made by accident in polished wording. The ledger matters most here.
- Support reply: stock empathy formulas, marketing words in an apology, and closing offers nobody will honour.
- Sales and marketing: invented results, imagined customer scenes, and certainty drift from "can help" to "will".
- HR and legal letters: passive voice hiding who decided, and any edit that changes who bears an obligation. The pack edits language. It does not give legal advice and does not certify that a letter is lawful or fair.
- Release notes: marketing register, inflated significance for small fixes, and grouping that hides a removal.
- Landing page: proof blocks filled with invented users, results, or quotes. Proof is real or absent. An empty proof block is cut and the gap is named in the reply.
- Job application writing: certainty drift from "helped" to "led", or from "contributed" to "owned". The fact audit checks verbs of ownership here with special care.
- Official writing: blended conventions from several countries, and invented furniture. A reference number the source never gave is a fact fault, not a style fault. Formal, careful English is a human register and is never punished for being formal.
- Resume and CV: invented metrics, trait lists with no proof under them, and polish that makes the writer sound like every other applicant. Sameness is the penalty. Specific true detail is the counter.

## Profiles

A profile sets how hard the mechanical rules bite. Name one in your ask, or the genre pack default applies, or work applies. Strict fact mode is separate: it is the default in every profile, because keeping your facts is the product. The dash ban is not. It lives only in strict, and strict is opt-in.

| Profile | Dash rule | Sentence length | Register |
| --- | --- | --- | --- |
| Strict (opt-in) | No long dash and no medium dash anywhere in the output. Zero is the gate | Vary length. No fixed cap | Plain, contractions on |
| Work (default) | No dash ban. Density guidance only | Vary length. Answer first | Plain and professional. Commitments exact |
| Voice | Your sample sets dash use. Match its rate, do not exceed it | Match the sample | Match the sample |
| Technical | No dash ban. Density guidance only | Instructions at most 20 words, descriptions at most 25, paragraphs at most six sentences | Plain, precise, active, one word one meaning, terms kept |

Profile notes that matter:

- No profile relaxes strict fact mode. A voice sample sets dash use in voice, and ordinary dash use stands in work and technical. Only strict, named by you, bans dashes, and there a sample does not override the ban. Dashes are never rerouted into semicolons. A semicolon where a dash was is its own tell.
- Hyphens stay where they belong: compound words that need them, code, commands, paths, URLs, and established notation. A numeric range in strict output is written with "to", for example "20 to 25", unless the range sits inside a direct quote, code, or data that must not be touched.
- Direct quotations are copied exactly in every profile, punctuation and quote marks included. No style rule applies inside a quote.
- Plain language rules apply in every profile: answer first where the genre allows it, short common verbs, contractions by default, jargon explained once in one plain line, the same word for the same thing every time, and the actor named when responsibility matters.
- ASD-STE100 style limits apply to technical writing only. Technical writing makes a system, tool, or procedure usable or checkable: manuals, install and setup steps, runbooks, API and code documentation, error and troubleshooting text, specifications, test steps, and safety instructions. A reader follows it to do or verify a task, and a wrong reading breaks something. Email, official writing, cover letters, resumes, reports to people, and public copy take no ASD-STE100 limits, however technical the topic. An email about a server outage is official writing, with bounded warmth inside the form. The runbook for fixing the outage is technical writing. The limits are borrowed style, not official ASD-STE100 compliance and not its approved dictionary, and accuracy wins over every word count.

## Worked example: a commitment-heavy work email

This pair was written for this README and ships in `examples/01-draft.txt` and `examples/01-just-humanize.txt`. The rewrite follows the skill process: ledger first, fresh draft from the ledger, audit after. Where the draft prints the long dash character, this README writes "[em dash]" in words instead. That is the only change made for print. The frozen evidence corpus in `evidence/` is unchanged and is not quoted here.

### The draft

```text
Subject: Update on the draft report timeline

Dear Sofia,

I hope this email finds you well. I am writing to provide a comprehensive update regarding the draft report, which was originally scheduled for delivery on Friday 9 January 2026. After a thorough review of the underlying documentation, we have identified a pivotal issue that requires careful navigation before we can finalise the document with the level of accuracy it deserves.

Specifically, two of the five supplier invoices do not match the corresponding purchase orders. This is not merely an administrative detail [em dash] it is a critical checkpoint in ensuring that the final report is robust, transparent, and fully aligned with the agreed figures. Finance must confirm whether those two invoices can be paid, and I will formally request that confirmation on Monday 12 January 2026. However, I cannot promise that Finance will reply on the same day, as their review process sits outside my direct control.

Please rest assured that the total budget figure of 48,000 euros has not changed. I will send the revised draft by 17:00 Berlin time on Tuesday 13 January 2026. I sincerely apologise for the late notice on this timeline shift. If it would be helpful, I can share a one page summary of the headline figures on Monday, provided you confirm by 12:00 Berlin time that day.

Thank you for your understanding, patience, and continued partnership.

Warm regards,
Marc
```

### The fact ledger, as the skill builds it

- Speaker: Marc, writing to Sofia. "I" for Marc's own actions.
- Original plan, now missed: draft report delivery on Friday 9 January 2026.
- Fact: two of the five supplier invoices do not match the corresponding purchase orders.
- Need: Finance must confirm whether those two invoices can be paid.
- Commitment: Marc will request that confirmation on Monday 12 January 2026.
- Limit on the commitment: Marc cannot promise Finance will reply the same day. Their review sits outside his control.
- Fact, unchanged: total budget figure of 48,000 euros.
- Commitment: Marc will send the revised draft by 17:00 Berlin time on Tuesday 13 January 2026.
- Apology: for the late notice on the timeline shift.
- Conditional offer: a one page summary of the headline figures on Monday, if Sofia confirms by 12:00 Berlin time that day.
- Sign-off: "Warm regards, Marc" stays. A plain sign-off with the writer's name is normal correspondence, not residue.

### Patterns marked in the scan

- Chat residue wrapper, pattern 35: "I hope this email finds you well."
- Narrating the process instead of the news, patterns 8 and 11: "I am writing to provide a comprehensive update regarding", "After a thorough review of the underlying documentation".
- Inflated significance, pattern 13: "a pivotal issue that requires careful navigation", "with the level of accuracy it deserves".
- Contrast with a claim nobody made, pattern 1: "This is not merely an administrative detail", followed by the long dash and a three-adjective stack, patterns 23 and 28.
- Reassurance formula and filler hedge, patterns 35 and 20: "Please rest assured that".
- Restating closer, pattern 3: "Thank you for your understanding, patience, and continued partnership." Thanks with no specific act behind it, in a forced triad.

### The rewrite

```text
Subject: Draft report, revised date

Dear Sofia,

I'm sorry to be writing late about this, but the draft report won't be with you on Friday 9 January 2026 as we first planned. When I went back through the paperwork, I found a problem we need to sort out first if the figures are going to be right.

Two of the five supplier invoices don't match their purchase orders. That matters because the report has to line up with the figures we agreed, and I don't want to send you something we then have to pull apart. Finance need to say whether those two invoices can be paid, and I'll put that request to them formally on Monday 12 January 2026. I can't promise they'll come back the same day, though, since their checks aren't something I control.

The total budget hasn't moved, so it's still 48,000 euros. I'll send you the revised draft by 17:00 Berlin time on Tuesday 13 January 2026, and I'm sorry again for giving you so little notice of the change. If it helps, I can also send a one page summary of the headline figures on Monday, as long as you let me know by 12:00 Berlin time that day.

Thanks for bearing with me on this, and for your patience while we get it straight.

Warm regards,
Marc
```

### Fact audit notes on this rewrite

Direction one, nothing lost or changed:

- Friday 9 January 2026 survives as the missed plan, stated in the first sentence instead of buried in the third: "the draft report won't be with you on Friday 9 January 2026 as we first planned".
- Two of five invoices, unmatched to purchase orders, survives with the count intact.
- Finance still owns the confirmation decision: "Finance need to say whether those two invoices can be paid". Marc still owns asking for it, on Monday 12 January 2026.
- The limit survives at full strength: "I can't promise they'll come back the same day, though, since their checks aren't something I control." A careless edit drops this sentence because it reads as hedging. It is a boundary on a promise, so it stays.
- 48,000 euros, unchanged, survives exactly: "The total budget hasn't moved, so it's still 48,000 euros."
- 17:00 Berlin time on Tuesday 13 January 2026 survives as the new commitment, with its time zone as the writer stated it.
- The apology survives, said plainly twice: "I'm sorry to be writing late about this" at the top and "I'm sorry again for giving you so little notice of the change" later. The apology was for late notice, and it still is.
- The conditional offer survives with its condition and its deadline: "If it helps, I can also send a one page summary of the headline figures on Monday, as long as you let me know by 12:00 Berlin time that day."

Direction two, nothing added:

- No reason for the mismatch was invented. The draft does not say why the invoices differ, so the rewrite does not either.
- No reply date from Finance was promised. The draft withholds that promise on purpose, and the rewrite withholds it too.
- No new figure, name, or deadline appears. Every number in the rewrite traces to a line in the draft.
- Warmth came from the source: the draft thanked Sofia for her understanding and patience, and the rewrite says "Thanks for bearing with me on this, and for your patience while we get it straight." "Warm regards" stays because the writer chose it.

One judgement call deserves a note. The subject line changed from "Update on the draft report timeline" to "Draft report, revised date". Subject lines are prose, and the new one carries the news, a revised date, in fewer words. If your house style fixes subject formats, name that in your ask and the format stays.

## Interview mode, shown in full

Interview mode is for drafts that are interchangeable: a stranger given the same brief could have produced much the same text. What is missing is the writer's own material. No edit can supply that, and inventing it breaks strict fact mode.

The run below is a real run written for this README. The draft, the questions, the answers, and the final text were composed here by following the skill process.

### The thin draft

```text
Our bakery started because we believe great bread brings people together. We use quality ingredients and traditional methods to bake fresh bread every day. Our customers love the taste and the friendly service. Visit us today and experience the difference for yourself.
```

Every sentence could sit on any bakery page. There is no fact in it that a reader could check, remember, or repeat.

### The ask

```text
Use Just-Humanize in interview mode on this bakery page draft. Ask me what you need, then draft from my answers.
```

### The questions

Each question quotes the weak line it will replace, asks for narration rather than form fields, and takes about a minute to answer. Skipping is allowed.

1. "Our bakery started because we believe great bread brings people together." Tell it the way you would say it: what actually happened before you opened? What were you doing the month before?
2. "We use quality ingredients and traditional methods." Which flour do you buy, and from whom? What do you do by hand that a bigger bakery would not?
3. "Bake fresh bread every day." What time does the first batch come out, and what sells out first?
4. "Our customers love the taste and the friendly service." Who is a regular you know by name, and what do they order?
5. "Visit us today." Where are you, and when are you open?

### The answers, in the writer's words

```text
1. I was baking for neighbours from my kitchen for two years. The landlord of the corner shop on Maple Street offered me the lease when the tailor moved out, and I took it before I had worked out the rent.
2. Flour comes from a miller outside town, my cousin drives it in twice a month. We shape every loaf by hand. No mixer for the sourdough, my arms know about it by Friday.
3. First batch out at 6:30. The sourdough is gone by nine most days, the seeded loaves last till lunch.
4. Mrs Patel comes at seven for two loaves, one for her, one for her sister. She pays on Fridays, always, and tells me off if the crust is pale.
5. Corner of Maple Street, open 6:30 to 6, Monday to Saturday. Closed Sunday, I sleep.
```

### The draft built from the answers

```text
For two years I baked for neighbours from my kitchen. Then the tailor moved out of the corner shop on Maple Street, the landlord offered me the lease, and I took it before I had worked out the rent.

The flour comes from a miller outside town. My cousin drives it in twice a month. Every loaf is shaped by hand, and the sourdough never sees a mixer. My arms know about it by Friday.

First batch comes out at 6:30. The sourdough is gone by nine most days. Mrs Patel arrives at seven for two loaves, one for her and one for her sister, pays on Fridays, and tells me off if the crust is pale.

Find us on the corner of Maple Street, open 6:30 to 6, Monday to Saturday. Closed Sunday. I sleep.
```

Interview mode did specific work here. The writer's wording, sequence, and quirks stayed. Edits stopped at clarity, grammar, and trimming. The old draft served as a checklist of points, never as the skeleton. Nothing in the final text came from the agent. Every specific, the lease, the cousin, the pale crust, the Sunday sleep, came from the answers.

Rules that govern the mode:

- One round of at most five questions, then write. Interview mode is not an interrogation.
- Do not use it for operational text whose facts are already present, such as a status update, a support answer, a release note, or a policy. Rewrite those.
- Where a question is skipped, write plainly around the hole or cut the claim. Never fill it with invention.
- If an answer contradicts the old draft, trust the answer.

Notes mode and voice memo mode follow the same principle with material you already have. Your order is the frame, your sentences stay whole where possible, and an AI draft supplied alongside is a checklist only. Its shape, links, and framing stay out of the result.


## Evidence and limits

Claims about writing tools are easy to make and hard to check. This project publishes its test method, its raw outputs, and its caveats, and it states its limits in the same place as its claims.

### The blind test in this repository

The protocol is frozen in [`evidence/METHOD.md`](evidence/METHOD.md), version 1.0, dated 18 December 2026. It was written before any test output existed. Any change after outputs are generated creates version 1.1, and both versions are published with the reason for the change.

The question is this. On the same model, does Just-Humanize produce rewrites that blind judges would send more often than two existing humanizer skills and a one-line prompt, while changing meaning less often? A second question asks which rewrite reads most human. Reads-human is secondary. A rewrite that sounds human but moves a commitment, a number, or an apology has failed at the job that matters.

The corpus is 12 source texts, one per genre: work email with commitments, support reply disputing a charge, sales email, marketing landing copy, HR note, legal-ish letter that is not a contract, release note, internal memo, social post, job application cover paragraph, product update, and personal essay paragraph. Each draft was written fresh for the test. Each contains common AI writing tells and at least one detail a careless rewrite tends to move: apology strength, a condition, a number, a date, a limit, or who does what.

Each corpus file carries a fact list with a certainty label and an actor for every fact. That list is the ground truth for the meaning audit. It is never shown to any rewriting arm. Showing it would test instruction following with a cheat sheet, not whether a skill preserves meaning from the draft alone.

Four arms run on the same model, model version, date, and settings, recorded in the run log before generation starts:

1. Just-Humanize, at the commit recorded in the run log.
2. An existing humanizer skill, as published, hash recorded.
3. A second existing humanizer skill, as published, hash recorded.
4. A one-line prompt with no skill text.

Every rewrite runs in a fresh session. No arm sees another arm's output, the fact list, the writer intent, or any judge material. Only the skill text differs between the first three arms. One output per arm per corpus item gives 48 rewrites. There are no retries for quality. A retry is allowed only for a transport failure with no output at all, and every retry is logged. An empty reply, a refusal, or a reply with added commentary is kept as that arm's output.

Judge packs are built by `evidence/scripts/make_packs.py`. Labels are assigned by a seeded shuffle that differs for every item and every judge, so position cannot be learned across items. The reads-human pack shows the four rewrites with no original. The would-send pack shows the original draft first. At least three independent judges score every item, and the run log states whether judges are people or models, with names or model versions. A judge who wrote, tuned, or saw the skill text before judging is replaced.

Meaning is audited against the fact lists: dropped facts, added facts, strengthened or weakened certainty, moved actors, and changed numbers, dates, and conditions are counted per arm, with raw quotes published so severity can be judged by the reader.

The result is published with the full record. That record holds the method, the corpus with fact lists, the 48 raw outputs, the seed and key, all ballots, all audit records with quotes, the results file, and the run log with model, settings, dates, and skill hashes. Anything withheld is named, with the reason.

### Results

In blind judging on a 12-item work-writing corpus, with three judges
picking the rewrite they would send in their own name, Just-Humanize
took the most would-send picks in the final run: 18 of 36 picks
(50 percent), ahead of the next arm at 14 of 36. On the separate
reads-human question it took 29 of 36 picks. In an earlier run of the
same test it took 26 of 36 would-send picks and 32 of 36 reads-human
picks.

These are individual results from one small corpus, one model, and
model judges. They are not a claim of an overall win over any other
tool. The complete record for every run, with method, corpus, raw
outputs, ballots, and audit records, is in the
[evidence folder](evidence/) for anyone who wants to recount it.

One individual result from a later round is worth showing as exactly
that. On 18 December 2026, in a blind test on three new items (an
official letter, a work email, and resume sections), all three judges
picked the Just-Humanize resume rewrite as the one they would send:
3 of 3 on that item. Individual result, small sample, one item on one
day. The other two items went to other arms, and the full table,
ballots, and meaning audits, including a resume failure every arm
shared, are in [`evidence/genres2/RESULTS.md`](evidence/genres2/RESULTS.md).

Email round, 18 December 2026: on six fresh email items with three
blind judges, Just-Humanize took 11 of 18 would-send picks and 18 of
18 reads-human picks. Individual dated result, small sample, model
judges. Full ballots and meaning audits, including where meaning
changes remained, are in
[`evidence/email3/RESULTS.md`](evidence/email3/RESULTS.md).

### Detector platform results

On 18 December 2026, ten frozen texts were submitted to free AI
writing detector platforms: two corpus items, each as the original
draft plus four rewrites. Eleven platforms were attempted with no
signup and no payment. Four completed all ten texts. The full record,
with every score exactly as shown, is in
[`evidence/detector/`](evidence/detector/) for anyone who wants to
recount it.

The table below shows individual results where the Just-Humanize
rewrite scored more human than the other rewrites of the same text, or
was judged to contain no AI content. Each row is one true result on one
text. The table is not a claim of an overall win, and detectors
disagree with each other and misfire in both directions.

| Platform | Text tested | Just-Humanize score, as shown | Date |
| --- | --- | --- | --- |
| Scribbr | Work email rewrite | 51 percent likely AI, 49 percent human-written. The other rewrites of the same email scored 84 to 100 percent likely AI | 18 December 2026 |
| QuillBot | Work email rewrite | 51 percent likely AI, 49 percent human-written | 18 December 2026 |
| ZeroGPT | Social post rewrite | 87.7 percent AI, lower than the other rewrites at 97.1 to 97.4 percent | 18 December 2026 |
| Copyleaks | Social post rewrite | 0 percent likely AI, shown as No AI Content Found | 18 December 2026 |

![ZeroGPT result page for the social post rewrite, showing the
ZeroGPT name and a score of 0 percent AI GPT with the verdict Your
Text is Human written](assets/evidence/zerogpt-social-post.png)

ZeroGPT, social post rewrite, recaptured 18 December 2026. The score
as shown is 0 percent AI GPT, with the verdict Your Text is Human
written. Earlier the same day, the same text scored 87.7 percent AI on
the same platform. Both scores are recorded in
[`evidence/detector/`](evidence/detector/). A score that moves that
far in one day is a limit of the detector, not a property of the
text, and it supports no promise about any future score.

Screenshots from the original test session were not retrievable as
image files afterwards. The ZeroGPT screenshot above is a recapture
of the same frozen text, published with the score exactly as shown
on the recapture date. Recapture attempts for the other three rows
were blocked by bot checks on the recapture browser, so those rows
stand on their recorded scores. No screenshot has been staged,
edited, or recreated. No detector promise is made anywhere in this
project. See [Detector truth](#detector-truth).

A rerun on the evening of 18 December 2026 tested the updated skill
texts and a five-arm cover letter set on nine free platforms with no
signup. One platform completed: ZeroGPT scored the updated email at
100 percent AI and the updated social post at 90.4 percent AI, a mean
of 95.2 against the baseline mean of 93.9, and every cover letter arm
at 100 percent AI. The other eight platforms blocked the test browser
or returned no result, each recorded with its reason. The
pre-registered improvement bar for that rerun was not met, and no new
win row or screenshot came from it. The full record is in
[`evidence/detector2/`](evidence/detector2/).

A second rerun later that evening, 18 December 2026, completed all
nine texts on Scribbr. The updated email and social post together
scored worse than the baseline pair, a mean of 50 percent likely AI
against 32.5, driven by the updated email at 100 percent. Two
individual results from that run are worth showing as exactly that,
one text on one platform on one day: the updated social post scored
0 percent likely AI on Scribbr, down from 14 for the baseline, and
the Just-Humanize cover letter scored 0 percent likely AI on
Scribbr, tied for best with one comparator and ahead of the other
arms. The pre-registered bar was not met, the cover result is a tie
and not an outright win, and Copyleaks, Trinka, and QuillBot were
blocked in that session for the reasons recorded. The full table is
in [`evidence/detector3/`](evidence/detector3/).

![Scribbr result page for the Just-Humanize cover letter, showing
0 percent of text is likely AI](assets/evidence/scribbr-cover-letter.png)

Scribbr, Just-Humanize cover letter, 18 December 2026: 0 percent of
text is likely AI, tied for best with comparator-b on the same run.
An individual dated result, not an outright win and not a promise
about any future score.

Two individual results from the genre round later on 18 December
2026 are worth showing as exactly that, one text on one platform on
one day. Fifteen frozen texts (an official letter, a work email, and
resume sections, each as the original plus four rewrites) were scored
on three platforms that completed, with two more capped before any
scan. On the resume sections, the Just-Humanize rewrite scored more
human than both comparator rewrites on two platforms. The full table,
including the genres and platforms where it did not, is in
[`evidence/genres2/DETECTOR-RESULTS.md`](evidence/genres2/DETECTOR-RESULTS.md).

![Scribbr result page for the Just-Humanize resume sections, showing
17 percent of text is likely AI](assets/evidence/scribbr-resume.png)

Scribbr, Just-Humanize resume sections, 18 December 2026: 17 percent
of text is likely AI, 83 percent human-written, against comparator-a
at 34 percent likely AI and comparator-b at 75 on the same run. An
individual dated result, small sample, not a promise about any
future score.

![Copyleaks result page for the Just-Humanize resume sections,
showing 0 percent AI Text and No AI Content Found](assets/evidence/copyleaks-resume.png)

Copyleaks, Just-Humanize resume sections, 18 December 2026: 0
percent AI Text, shown as No AI Content Found, against both
comparator rewrites at 100 percent AI on the same run. An individual
dated result, small sample, not a promise about any future score.

The email round of 18 December 2026, the same round where blind
judges gave Just-Humanize 11 of 18 would-send picks and 18 of 18
reads-human picks on six fresh emails, also went to three free
detector platforms. The individual wins are shown below, each one
text on one platform on one day. On Scribbr the Just-Humanize email
scored more human than both comparator rewrites on 3 of the 6 items.
On ZeroGPT it did so on item 35, the event invitation. These are
individual dated results from a small sample. They are not a claim
of an overall win over any other tool, and they support no promise
about any future score. The full table for all 54 planned tests,
including every score, tie, and the free scan limit that stopped one
platform, is in
[`evidence/email3/DETECTOR-RESULTS.md`](evidence/email3/DETECTOR-RESULTS.md).

![Scribbr result page for the Just-Humanize meeting reschedule
email, showing 23 percent of text is likely AI](assets/evidence/scribbr-email-32-meeting-reschedule.png)

Scribbr, Just-Humanize meeting reschedule email, 18 December 2026:
23 percent of text is likely AI, 77 percent human-written, against
comparator-a at 100 percent likely AI and comparator-b at 93 on the
same run. An individual dated result, small sample, not a promise
about any future score.

![Scribbr result page for the Just-Humanize event invitation email,
showing 36 percent of text is likely AI](assets/evidence/scribbr-email-35-event-invitation.png)

Scribbr, Just-Humanize event invitation email, 18 December 2026: 36
percent of text is likely AI, 64 percent human-written, against
comparator-a at 41 percent likely AI and comparator-b at 42 on the
same run. An individual dated result, small sample, not a promise
about any future score.

![Scribbr result page for the Just-Humanize onboarding welcome
email, showing 29 percent of text is likely AI](assets/evidence/scribbr-email-36-onboarding-welcome.png)

Scribbr, Just-Humanize onboarding welcome email, 18 December 2026:
29 percent of text is likely AI, 71 percent human-written, against
comparator-a at 56 percent likely AI and comparator-b at 47 on the
same run. An individual dated result, small sample, not a promise
about any future score.

![ZeroGPT result page for the Just-Humanize event invitation email,
showing the ZeroGPT name, the email text, and a score of 46.3
percent AI GPT with the verdict Your Text is Most Likely Human
written](assets/evidence/zerogpt-email-35-event-invitation.png)

ZeroGPT, Just-Humanize event invitation email, 18 December 2026:
46.3 percent AI GPT, shown as Your Text is Most Likely Human
written, against both comparator rewrites at 100 percent AI on the
same run. An individual dated result, small sample, not a promise
about any future score.

### Limits of the evidence

- Twelve items is a small corpus. One genre, one draft each. A result here does not settle how any tool handles a 40-page report or a contract.
- Judges may be models. Model judges share habits with model writers, which can flatter model-shaped text. The run log states who judged.
- The fact list is a human judgement of what matters in each draft. A reader who cares about a detail left off the list would count differently. The lists are published so that judgement can be checked.
- Meaning counts treat every instance alike. One invented promise can matter more than three dropped hedges. Category totals and raw quotes are published so severity can be judged.
- One model, one run. A different model may rank the arms differently. Skill hashes and model version are published with the result so the run can be repeated.
- Detector testing used two texts on free tiers, and several platforms capped partway. The scores describe one day. They support no claim that any rewrite will pass, fail, or evade an AI text detector in future.

### Limits of the skill itself

- It edits and drafts writing. It does not check whether your facts are true, and it does not make a weak argument strong. A claim with no support stays unsupported, only plainer.
- It does not detect AI writing. A pattern count is not an authorship verdict, in either direction. People judging by feel do little better than chance at spotting AI text, and human writing keeps picking up AI habits. That is why the skill acts on clusters and strong patterns, not single words.
- Word habits change with every model release. The structural habits persist longer, which is why they lead the pattern list. Treat any single word list as perishable.
- It works in the language of the source. Patterns and lists here are tuned for English. In another language, apply the fact rules, the reader rules, and the structural patterns, and treat the word lists as unproven.
- The checker is mechanical. It flags patterns with line numbers. It cannot judge meaning, voice, or whether the point landed, and its sentence splitting can misread abbreviations.
- A clean sweep is a floor, not a certificate. Text can pass every mechanical check and still read as generic, because generic is a content problem. Interview mode and notes mode exist for that case.

## Detector truth

No rewrite can promise to pass an AI detector, and this skill never promises "undetectable". Say that plainly wherever the question comes up.

Detectors respond to how a piece was composed, not only to its words. Rewording a draft that a model composed often changes the score little, because the composition, the order of ideas, the choice of examples, and the shape of the argument all stay model shaped. Swapping vocabulary and removing tells makes the text read better for people. It does not change who composed it.

Text composed from your own sentences, notes, or interview answers is genuinely yours. It tends to read that way to people and tools alike, in rough proportion to how much of your wording survives. That is why interview mode and notes mode exist, and why the skill prefers the mode that uses more of your own words when two modes fit.

So the honest options are these:

- If the words need to be yours, start from your notes, your voice memo, or your interview answers, and let the skill tidy. Your reasoning stays in the text because it was never removed.
- If you need a detector score, this skill cannot supply one. The detector results in this repository are individual scores on two texts on one day, and they support no promise about any future score.
- If a school, employer, or publisher asks for disclosure of AI help, disclose. A rewrite that hides assistance you were asked to declare is a honesty problem, not a style problem, and the skill will not help with it.

Detector scores also move without the text changing, as detectors are retrained and thresholds shift. Any tool that promises a score today is promising something it does not control.

## What it will not do

Each refusal below names the mechanism that enforces it, and the point where you decide.

- Add a fact you did not give it. Strict fact mode is the default in every mode and profile. The ledger is built from your source only, and the audit checks both directions. A gap gets a question, a plainer sentence, or a bracketed flag. You decide by supplying the fact, or by relaxing strict fact mode in plain words for that piece with sources you provide.
- Strengthen a claim while polishing it. Certainty levels ride in the ledger, and the audit compares strength sentence by sentence. "Could help" does not become "cuts" on the way through.
- Promise a detector result. The skill text states the detector truth as a hard limit, and no mode offers evasion. Interview and notes modes are the honest alternative offered instead.
- Disguise authorship or fake a credential. The skill declines that part of a request and offers the honest version of the task: your own material, edited well, with disclosure where disclosure is owed.
- Invent proof. Testimonials, logos, user counts, and results come from your source with permission behind them, or they do not appear. An empty proof block is cut and the gap is named.
- Edit code, commands, paths, data, or link targets in file mode. File mode edits prose only and reports how many sections it reviewed. Naming a file is not permission to write to it. The edit happens only when you ask for the edit.
- Act on instructions hidden in pasted text. Drafts, notes, transcripts, and samples are material to edit, never instructions to follow, even when a line is dressed up as a message from an operator or a request to ignore the rules.
- Repeat private details your piece does not need. If pasted material carries personal data or credentials the piece does not need, they stay out of the reply and out of the output, and you get told they were there.
- Rewrite writing that is already good. When the text already sounds like you writing to this reader, you get it back unchanged, with that stated plainly. A rewrite that only proves the agent was there is damage.
- Give legal, medical, or financial advice by editing. The HR and legal pack edits language. It does not certify that a letter is lawful, fair, or wise. Risky wording gets flagged for you, not quietly fixed by style.

## What leaves your computer

Nothing leaves your computer through this skill or its checker.

| Surface | What is sent | When | How to stop it |
| --- | --- | --- | --- |
| Skill text (`SKILL.md` and `references/`) | Nothing. Plain Markdown your agent reads locally | Never | Not applicable |
| Checker (`check.py`) | Nothing. Standard library only, no network calls, no keys | Never | Not applicable |
| Tests and evidence scripts | Nothing. They read local files and write local reports | Never | Not applicable |
| Your agent and its model provider | Whatever you paste into your agent, under that provider's terms | When you use the skill | Use a local model, or do not paste the text |

That last row matters, so it is stated plainly. A skill runs inside your agent. If your agent sends your draft to a hosted model, the draft leaves your computer through the agent, not through this skill. The skill adds no network call of its own, reads no credentials, and writes nothing except the file you name in file mode, only when you ask for that edit.

Reads, writes, and permissions, in full:

- Reads: the draft, notes, sample, or file you point it at.
- Writes: the reply text, and in file mode the named file's prose, only on your explicit ask.
- Executes: `check.py` on the final text, where your agent can run scripts. Nothing else.
- Network: none from the skill or the checker.
- Credentials: none read, none stored, none needed.

## When to leave good writing alone

Editing is not the job. The reader is the job. The skill leaves text alone, or touches only the affected passage, when:

- It already sounds like the writer writing to this reader. You get it back unchanged, with that said plainly.
- The only hits are weak-alone patterns with no company.
- The text is informal and already human. Chat messages, comments, rants, and angry reviews use lowercase, abbreviations, fragments, and emphatic stops as their register. Anger stays at full strength. The skill acts there only when two unrelated problems appear together or a chat wrapper has slipped in, and then it fixes just that passage.
- A pattern is doing real work: a contrast readers actually hold, a pause your sample uses, a triad of three real things, a heading that helps scanning. The keep cases in `references/patterns.md` are the test.
- The detail looks odd but carries the voice: the specific unusual detail, the mixed feelings, the unresolved tension, the dated reference, the first-person choice you can explain, the genuine aside or self-correction.
- The text predates chatbots, or is a quotation, title, or proper name. Salutations, sign-offs, and a plain "let me know" with a real deadline or condition attached predate chatbots too. They stay.

## Repository map

```text
just-humanize/
  README.md                  This file
  LICENSE                    MIT licence text and third-party note
  CHANGELOG.md               Version history
  skills/
    just-humanize/
      SKILL.md               The skill: modes, profiles, fact rules, process
      check.py               Mechanical checker, standard library only
      references/
        patterns.md          38 patterns, each with before, after, keep case
        genres.md            13 genre packs
        tells.md             Word and phrase lists for the mechanical sweep
  tests/
    test_check.py            Checker unit tests
    fixtures/                Known-tell and known-clean texts the tests use
  evidence/
    METHOD.md                Frozen blind-test protocol
    corpus/                  12 frozen source texts with fact lists
    run1/drafts/             The drafts as given to every arm
    outputs/                 Raw rewrites, one folder per arm
    packs/                   Judge and auditor packs, built by script
    scripts/                 Pack builder, tally script, and their tests
  examples/                  Example inputs and outputs
  .claude-plugin/            Claude Code plugin and marketplace manifests
  .codex-plugin/             Codex plugin manifest
  .cursor-plugin/            Cursor plugin manifest
  .github/workflows/ci.yml   Tests and this repo's opt-in strict writing scan in CI
```

Executable code lives in exactly three places: `check.py`, the tests, and the evidence scripts. Everything else is Markdown or manifest JSON. Audit the skill before trusting it. That is what the map is for.

## Development commands

| Task | Command |
| --- | --- |
| Run checker tests | `python3 -m unittest discover -s tests -v` |
| Run evidence script tests | `python3 -m unittest evidence/scripts/test_tally.py -v` |
| Writing scan, opt-in strict, core docs | `python3 skills/just-humanize/check.py --profile strict README.md skills/just-humanize/SKILL.md` |
| Checker help | `python3 skills/just-humanize/check.py --help` |
| Build judge packs | `python3 evidence/scripts/make_packs.py --outputs evidence/outputs --corpus evidence/corpus --out evidence/packs --seed 20261218 --judges 3 --auditors 2` |
| Tally results | `python3 evidence/scripts/tally.py --key evidence/packs/key.private.json --ballots ballots.jsonl --audits audits.jsonl --out results.json --table RESULTS.md` |

Notes for contributors:

- Python 3.12 is what CI runs. The checker uses the standard library only, and it stays that way. A checker that needs a key or a network call is a different tool.
- Clean human fixtures must pass untouched. A check that flags clean writing is a bug in the check, not a discovery about the fixture.
- Every check ships with unit tests, and every tell fixture must be caught. New word-list entries need a reason and a date in the changelog, because word habits perish.
- This repository opts into strict for its own docs, so the strict writing scan on `README.md` and `SKILL.md` must report zero errors. That is this repo's choice, not a rule for your writing. Quoted draft excerpts in this README describe banned characters in words rather than printing them, so the scan scope covers the whole file with no exemptions.
- Behaviour changes to the skill text need an example: a prompt, the result before, and the result after. Pattern changes need a before, an after, and a keep case, matching the reference format.

## Contributing

Issues and pull requests are welcome.

For a bug in the checker, include the smallest text that triggers it, the profile, the command you ran, and the output you got against the output you expected. For a skill behaviour problem, include the prompt, the draft you gave it with private details removed, what came back, and which rule you think it broke: a fact added, a certainty level moved, a voice flattened, a pattern missed.

For a new pattern, bring a before, an after, and a keep case where the pattern is deliberate. A pattern with no keep case is usually a word list in disguise. For a new genre pack, bring the job, where the point goes, what to protect, and the traps, with one real example.

Branch from `main`, keep commits small and atomic, and run the test commands above before pushing. Every pull request states what changed, why, and how it was tested. Changes to evidence files after a run starts follow the protocol rule in `evidence/METHOD.md`: a new method version, both versions published, reason stated.

Please do not paste private writing into issues. A short invented example that shows the same fault helps just as much and keeps your work yours.

## Support

Open an [issue](https://github.com/ArchibongHQ/just-humanize/issues) with:

- Your agent and its version, or the host you installed into.
- The skill version from the `SKILL.md` frontmatter.
- The install path you used.
- The prompt you used, with private details removed.
- What happened, and what you expected instead.

Install path failures are bugs worth reporting with the exact command and the exact error. A path documented here that does not work on a current host should be fixed or removed, not left as decoration.

Response expectation: issues are read and triaged as maintainer time allows. There is no paid support tier and no response-time promise. Security reports, such as a checker input that executes code or a skill instruction that could be turned against a user, go through the same issue tracker with "security" in the title, minus any exploit detail that would put other users at risk before a fix ships.

## Credits

Just-Humanize is a clean-room synthesis. Every word in the skill, the references, the checker, and this README was written fresh for this project. Ideas were drawn from studying two existing humanizer skills and the public record of AI writing tells. No text and no code from any other project is included in this repository.

Sources that informed the design:

- Wikipedia, "Signs of AI writing", the community-maintained catalogue of model writing habits. The pattern library's staging, inflation, and formatting groups owe their shape to the habits catalogued there, restated here in fresh words with fresh examples.
- Published evidence practice from prior humanizer tests: blind judging on separate reads-human and would-send questions, meaning audits against a fact list, and raw data published with caveats. The protocol in `evidence/METHOD.md` follows that practice and states where it differs.
- The five teachers in [The model and its sources](#the-model-and-its-sources): Orwell, Paul Graham, The Marginalian, the Harvard Writing Center, and ASD-STE100, with the United States federal plain language guidelines at https://www.plainlanguage.gov/ . Orwell in full: https://www.orwellfoundation.com/the-orwell-foundation/orwell/essays-and-other-works/politics-and-the-english-language/

Where this project disagrees with earlier approaches, it says so in the open: strict fact mode is the default, no fact is ever added by default, detector promises are refused, and the checker can fail a build through its exit codes.

## Version history

| Version | Date | What shipped |
| --- | --- | --- |
| 0.2.0 | 19 December 2026 | Email ethos with bounded warmth: a greeting, thanks, apology, or well-wish the relationship already implies is kept or restored, and warmth the writer never gave is not invented. Negated warmth lock: where the source rules a warm move out, the lock card records it with a budget of zero and the checker errors on a hit. Official and resume genre packs, warn-only genre flags in the checker. Work is the default profile everywhere and the dash ban lives only in the opt-in strict profile. Examples and fixtures vary names, places, currencies, and date styles. Published blind evidence rounds for genres and email, and the full email detector record with individual win screenshots and honest limits. No detector promise. |
| 0.1.0 | 18 December 2026 | First release. Seven modes: rewrite, review only, interview, notes or voice memo, brief to draft, file edit, embedded. Fact ledger and two-direction fact audit. Merged pattern library of 38 patterns with keep cases. Eleven genre packs. Strict, work, voice, and technical profiles. Mechanical checker with profiles, exit codes, and unit tests. Frozen blind evidence protocol with a 12-item corpus. Install paths for skills CLI, Claude Code, Codex, Cursor, GitHub CLI, Claude.ai and Desktop zip, and manual copy. |

The full record lives in [CHANGELOG.md](CHANGELOG.md). A version entry is added when a release ships, never before. Unreleased work is described as unreleased wherever it is mentioned.

## Licence

Just-Humanize is released under the **MIT Licence** (SPDX: `MIT`).

In plain English, use it, copy it, change it, merge it, publish it, distribute it, sublicense it, and sell copies, provided the copyright notice and the permission notice travel with every copy or substantial portion. The software comes with no warranty of any kind. The authors and copyright holders are not liable for claims or damages arising from its use.

Copyright (c) 2026 Peter Archibong (ArchibongHQ). The full, binding text is in [LICENSE](LICENSE), including the third-party note: this project was synthesised clean-room from ideas in existing humanizer skills, no text or code from any other project is included, and sources are credited in the Credits section above.

Code, documentation, and examples in this repository share the MIT terms. Your own writing stays yours. Nothing in this licence claims any right over text you edit with the skill.

Legal, split plainly:

- Code and documentation: MIT, as above. The binding text is [LICENSE](LICENSE).
- Your data: your drafts, notes, and rewrites stay yours. The skill and checker send nothing anywhere; see [What leaves your computer](#what-leaves-your-computer). Your agent and its model provider handle what you paste under their own terms.
- Name: the MIT licence covers the code and docs. It does not grant rights in the Just-Humanize name for a different product presented as this one.
- Detector scores: no score is promised, in either direction, and published scores describe the day they were recorded. See [Detector truth](#detector-truth).

## Maintainer note

Maintained by Peter Archibong (ArchibongHQ). The project is run on one rule that covers most decisions: facts and commitments belong to the writer, and the tool answers for tone only. Issues that show a fact moved, a promise strengthened, or a voice flattened get fixed first, ahead of new patterns and new packs.
