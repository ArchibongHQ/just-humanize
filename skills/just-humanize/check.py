#!/usr/bin/env python3
"""Mechanical writing checker for Just-Humanize.

Flags common AI writing tells with line numbers. It never rewrites text.
A finding is a prompt to look, not a verdict on authorship.

Standard library only. No network. No keys.
"""

import argparse
import json
import re
import statistics
import sys
from collections import Counter

PROFILES = ("work", "voice", "technical", "strict")

# Work is the default. Strict is opt-in: it is the only profile that
# bans dash characters outright. No profile assumes a country,
# currency, date order, or time zone, and the checker does no date
# or currency parsing at all, so every format passes through alike.
DEFAULT_PROFILE = "work"

# Thresholds per profile. Counts are minimum hits before a density check
# fires, so one natural instance in a long text stays quiet.
THRESHOLDS = {
    "strict": {"semicolons": 2, "triads": 2, "exclamations": 2, "transitions": 1},
    "work": {"semicolons": 3, "triads": 3, "exclamations": 3, "transitions": 2},
    "voice": {"semicolons": 3, "triads": 4, "exclamations": 4, "transitions": 1},
    "technical": {"semicolons": 4, "triads": 3, "exclamations": 2, "transitions": 1},
}

STOCK_WORDS = (
    "delve tapestry intricate intricacies pivotal vibrant meticulous seamless "
    "seamlessly unlock unlocks elevate elevates empower empowers streamline "
    "streamlines supercharge revolutionize revolutionise revolutionizing "
    "harness harnesses foster fosters underscore underscores illuminate "
    "illuminates elucidate myriad plethora beacon symphony kaleidoscope "
    "intertwine intertwined transcend transcends exemplify exemplifies "
    "bolster bolsters underpin underpins commendable indelible poignant "
    "unwavering tireless timeless utilize utilizes leveraging synergy "
    "synergies cutting-edge game-changer game-changing ever-evolving "
    "world-class best-in-class next-level utilise utilises "
    "organise organises optimise optimises maximise maximises"
).split()

STOCK_PHRASES = (
    "in today's fast-paced world", "ever-changing landscape",
    "shed light on", "stands as a testament", "a testament to",
    "key takeaway", "paving the way", "look no further",
    "navigate the complexities", "harness the power",
    "thrilled to announce", "excited to announce",
    "important to note", "worth noting", "at its core",
    "when it comes to", "in the realm of", "plays a crucial role",
    "plays a vital role", "rich tapestry", "delve into",
    "in the world of", "stands out as", "a wide range of",
    "it is important to", "it's important to",
)

FILLER_TRANSITIONS = (
    "additionally", "furthermore", "moreover", "notably", "importantly",
    "critically", "ultimately", "in fact", "lastly", "that said",
    "needless to say", "in other words", "on the other hand",
    "as a result", "in addition", "first and foremost",
)

PAUSE_AND_POINT = (
    r"here'?s (?:the thing|what|why|how)",
    r"let me (?:be clear|explain|break it down)",
    r"let'?s (?:dive|break it down|unpack|explore)",
    r"\bnotice how\b",
    r"\bas you can see\b",
    r"\blet that sink in\b",
    r"\bthe bottom line is\b",
    r"\bthink about it\b",
    r"\bpause and consider\b",
    r"^(?-i:[A-Z][A-Za-z ]{2,30}: [a-z])",
)

CONTRAST_STAGING = (
    r"\bnot (?:just |only |merely )?[^.!?;]{1,60}?\bbut (?:also )?",
    r"\bit'?s not [^.!?;]{1,60}?[,.;] it'?s\b",
    r"\bisn'?t [^.!?;]{1,60}?[,.;] it'?s\b",
    r"\bnot about [^.!?;]{1,60}?[,.;] (?:it'?s|but)\b",
    r"\brather than [^.!?;]{1,60}?[,.;] (?:it|this|we)\b",
)

RESTATING_CLOSERS = (
    "in conclusion", "to sum up", "in summary", "all in all",
    "at the end of the day", "in the end", "this shows that",
    "this demonstrates that", "this highlights", "this underscores",
    "overall,", "taken together",
)

# Stock closers fail the rewrite sweep in SKILL.md. The checker flags
# them as warnings, like bold labels, because it cannot see the ledger
# a closer might trace to. Phrases match whole; patterns cover the
# journey closer and a thank-you followed by a noun list.
STOCK_CLOSERS = (
    "through our doors", "continued partnership", "continued dedication",
    "support you can rely on", "welcome the opportunity",
)
STOCK_CLOSER_PATTERNS = (
    r"thank(?:s| you) for being part of (?:our|this) journey",
    r"your journey with us",
    r"thank you for your understanding\s*,\s*\w+(?:\s+\w+)?\s*,?\s+and\s+\w+",
)
META_OPENINGS = (
    r"(?im)^[ \t]*i am writing (?:with an update|about|in relation to)\b",
)

# Stock enthusiasm openers, mostly cover letters. Enthusiasm attached to
# a specific reason later in the piece is the writer's call; the formula
# at the top says nothing a swap of company name would change.
ENTHUSIASM_OPENERS = (
    r"(?im)^[ \t]*i(?: am|'m) (?:thrilled|excited|delighted|eager) to "
    r"(?:apply|express|submit)\b",
    r"(?im)^[ \t]*i was (?:thrilled|excited|delighted) to "
    r"(?:see|find|come across)\b",
    r"(?im)^[ \t]*i am writing to express my "
    r"(?:keen|strong|great|genuine) interest\b",
    r"(?im)^[ \t]*it is with (?:great )?(?:enthusiasm|excitement) that\b",
)

# Trait claims. One trait is a claim the writer owns; a cluster with no
# number or example in the same paragraph is praise with nothing under it.
TRAIT_WORDS = (
    "dedicated passionate hardworking hard-working detail-oriented "
    "organised organized motivated dynamic proactive diligent reliable "
    "enthusiastic committed driven versatile resourceful conscientious "
    "results-driven team-player self-starter go-getter"
).split()
EVIDENCE_MARKERS = ("for example", "for instance", "such as")

# Genre round 2 flags: official, email, and resume patterns that can be
# checked mechanically. Every one is a warning in every profile (see
# severity_for): form varies by country and house style, so the writer
# decides. None of them scores authorship, readability, or keyword match.
CEREMONIAL_OPENERS = (
    r"i hope this (?:email|letter|message) finds you well",
    r"i hope you are well",
    r"i wanted to reach out",
    r"i am reaching out to you today",
)
WIND_UP_OPENERS = (
    r"please be advised that",
    r"it is important to note that",
    r"kindly note that",
    r"i am writing to inform you that",
    r"please note that",
)
VAGUE_SUBJECTS = frozenset((
    "quick question", "update", "hello", "hi", "following up",
    "checking in", "important matter", "official letter",
    "regarding the above",
))
VAGUE_SUBJECT_PHRASES = (
    "quick question", "following up", "checking in", "important matter",
    "official letter", "regarding the above",
)
DUTY_BULLET_OPENERS = ("responsible for", "duties include", "tasked with")

# Email ethos flags, warn only in every profile (severity_for leaves
# them warnings, strict and technical included). Stock warmth is the
# formula that fits any reader; a thanks for one named thing is not
# in this list and stays quiet. The hesitate line is stock only when
# no contact detail stands near it, so it is checked separately.
STOCK_WARMTH = (
    r"i hope you(?:'re| are) doing well",
    r"i hope all is well with you",
    r"i hope this (?:email|letter|message) finds you in good "
    r"(?:health|spirits)",
    r"wish(?:ing)? you all the best",
    r"thank(?:s| you)(?: so much)? for your continued "
    r"(?:support|loyalty|business|custom)",
    r"your (?:support|loyalty) means (?:the world|everything) to us",
    r"we (?:truly |really )?value your (?:business|custom|loyalty)",
    r"at your earliest convenience",
)
HESITATE_LINE = (r"(?:please )?do not hesitate to "
                 r"(?:contact|reach out to) (?:me|us)")
# A warm move, counted loosely: please counts, because in many
# registers it is the politeness move, and charging a writer for
# using it would punish form, not coldness. Stock warmth counts as
# attempted warmth here; its own flag carries that fix.
WARM_MOVE = re.compile(
    r"\b(?:thank|thanks|sorry|apolog\w+|welcome|please|appreciat\w+|"
    r"glad|pleased|congratulations|well done|good luck|take care|"
    r"hope you|hope all|wishing|warm regards|warmly|best wishes|"
    r"enjoy)\b", re.I)
# Warm moves a lock card may negate. The checker cannot see the
# source, so the writer or agent passes the negated kinds in with
# --forbid-warm. A hit is then a lock violation, not a style warning:
# entailed warmth never overrides an explicit no-thanks, no-apology,
# no-greeting, or no-well-wish lock.
WARM_KINDS = ("thanks", "apology", "greeting", "well-wish")
NEGATED_WARM_PATTERNS = {
    "thanks": r"\b(?:thank|thanks|thank you|grateful|appreciat\w+)\b",
    "apology": r"\b(?:sorry|apolog\w+|regret)\b",
    "greeting": r"(?im)^[ \t]*(?:hi|hey|hello|dear|good (?:morning|"
                r"afternoon|evening))\b[^,\n:]{0,40}[, :]",
    "well-wish": r"\b(?:hope you(?:'re| are)? (?:well|doing well)|"
                 r"hope all is well|best wishes|wishing you|"
                 r"good luck|take care|get well soon|happy birthday|"
                 r"congratulations)\b",
}
GREETING_RE = re.compile(
    r"(?im)^[ \t]*((?:hi|hey|hello|dear)\s+[^,\n:]{1,40})[, :]")
SIGNOFF_RE = re.compile(
    r"(?im)^[ \t]*(warm regards|kind regards|best regards|regards|"
    r"yours sincerely|yours faithfully|sincerely yours|sincerely|"
    r"respectfully|warmly|best wishes|all the best|best|cheers|"
    r"thanks|thank you|take care|talk soon|see you soon)[,!]?[ \t]*$")
FORMAL_TITLES = frozenset((
    "sir", "madam", "dr", "mr", "ms", "mrs", "miss", "professor",
    "prof", "reverend", "honourable", "honorable", "hiring",
))

CHAT_RESIDUE = (
    "as an ai", "as a language model", "i cannot browse",
    "i can't browse", "my training data", "my knowledge cutoff",
    "i hope this helps", "happy to help",
    "great question", "certainly!", "here is a revised version",
    "here's a revised version",
    "let me know if you'd like me to", "let me know if you would like me to",
    "feel free to ask", "is there anything else",
    "i apologize for the confusion", "sorry for the confusion",
    "as mentioned earlier", "in this response",
)

HEDGES = (
    "arguably", "perhaps", "maybe", "possibly", "potentially", "somewhat",
    "relatively", "fairly", "quite", "rather", "generally", "typically",
    "usually", "might", "could", "seems", "appears", "likely", "probably",
    "very", "really", "extremely", "highly", "truly", "incredibly",
    "in some cases", "to some extent", "in many ways", "sort of",
    "kind of", "more or less",
)

IMPERATIVES = frozenset(
    "add check click configure create delete enter go install make open "
    "press remove restart run save select set update use verify ensure "
    "turn plug connect disconnect replace move copy paste type choose "
    "confirm review send submit download upload enable disable".split()
)

# Passive voice, technical profile only. A be verb plus a past
# participle is a prompt to name the actor, not proof of a fault:
# the actor may be unknown, and some hits are plain states. The
# participle must run to four letters or more, so "is red" stays
# quiet, and irregular participles are listed because they do not
# end in ed. Get passives and reduced clauses are not caught.
PASSIVE_RE = re.compile(
    r"\b(?:am|is|are|was|were|be|been|being)\s+"
    r"(?:not\s+|never\s+|also\s+|then\s+|\w+ly\s+)?"
    r"(?:[a-z]{2,}ed|shown|given|taken|written|broken|chosen|driven|"
    r"hidden|known|seen|done|made|sent|built|kept|held|found|"
    r"brought|thought|taught|caught|sold|told|paid|fed)\b", re.I)

EMOJI_RE = re.compile(
    "[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\uFE0F]"
)
WORD_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9'-]*")


def _blank(match):
    return "".join("\n" if ch == "\n" else " " for ch in match.group(0))


def mask(text, mask_quotes):
    """Blank out code, URLs and link targets, keeping line positions.

    Quoted spans are also blanked when mask_quotes is set, so vocabulary
    checks judge the writer's words, not words being quoted or discussed.
    """
    out = re.sub(r"```.*?```|~~~.*?~~~", _blank, text, flags=re.S)
    out = re.sub(r"(?m)^(?:    |\t).*$", _blank, out)
    out = re.sub(r"`[^`\n]*`", _blank, out)
    out = re.sub(r"https?://\S+|www\.\S+", _blank, out)
    out = re.sub(r"\]\([^)]*\)", _blank, out)
    if mask_quotes:
        out = re.sub(r'"[^"\n]*"|\u201c[^\u201d\n]*\u201d', _blank, out)
    return out


def line_of(text, offset):
    return text.count("\n", 0, offset) + 1


def excerpt(text, offset, span=80):
    start = text.rfind("\n", 0, offset) + 1
    end = text.find("\n", offset)
    if end < 0:
        end = len(text)
    line = text[start:end].strip()
    return line[:span]


def sentences(masked):
    """Return (line, text, is_list_item) for each sentence-like unit."""
    found = []
    for match in re.finditer(r"[^.!?\n]+(?:\n(?!\s*\n)[^.!?\n]+)*[.!?]+"
                             r"|[^.!?\n]+(?=\n\s*\n|\Z)", masked):
        raw = match.group(0).strip()
        if not raw or raw.startswith("#") or raw.startswith("|"):
            continue
        is_list = bool(re.match(r"(?:[-*+]|\d+[.)])\s", raw))
        clean = re.sub(r"^(?:[-*+]|\d+[.)])\s+", "", raw)
        clean = clean.replace("\n", " ")
        if len(WORD_RE.findall(clean)) >= 2:
            found.append((line_of(masked, match.start()), clean, is_list))
    return found


def severity_for(check, profile):
    # Fairness guard, enforced here and not only in prose: correct,
    # formulaic writing, including patterns common for writers in a
    # second language, is a warning at most. Only chat residue, a
    # negated warm move, and the opt-in strict dash ban error. The
    # technical ASD-STE100 style flags warn only: accuracy can need
    # a longer sentence, and the checker cannot see the reason.
    if check in ("chat-residue", "negated-warmth"):
        return "error"
    if check == "banned-dash":
        # Only the opt-in strict profile bans dashes. Everywhere else
        # dash density is guidance, never an error, so a writer whose
        # house style or language uses dashes is not failed for it.
        return "error" if profile == "strict" else "warning"
    return "warning"


def check_text(text, profile=DEFAULT_PROFILE, forbidden_warm=()):
    """Run every check. Return (findings, stats)."""
    if profile not in PROFILES:
        raise ValueError("unknown profile: %s" % profile)
    forbidden_warm = tuple(forbidden_warm or ())
    unknown_warm = [k for k in forbidden_warm if k not in WARM_KINDS]
    if unknown_warm:
        raise ValueError("unknown warm kind: %s" % ", ".join(unknown_warm))
    limits = THRESHOLDS[profile]
    structural = mask(text, mask_quotes=False)
    vocab = mask(text, mask_quotes=True)
    words = WORD_RE.findall(vocab)
    word_count = max(len(words), 1)
    sents = sentences(vocab)
    findings = []

    def add(check, line, message, at=None):
        findings.append({
            "check": check,
            "severity": severity_for(check, profile),
            "line": line,
            "message": message,
            "excerpt": excerpt(text, at) if at is not None else "",
        })

    def density(count):
        return count * 100.0 / word_count

    # Negated warm moves from the lock card. Vocab masking keeps a
    # quoted tell from being charged to the writer.
    for kind in forbidden_warm:
        for match in re.finditer(NEGATED_WARM_PATTERNS[kind], vocab,
                                 flags=re.I):
            add("negated-warmth", line_of(vocab, match.start()),
                "lock card negates %s, so entailed warmth cannot add "
                "it: %s; cut the move or get the writer to lift the lock"
                % (kind, " ".join(match.group(0).split())[:60]),
                match.start())

    # Dash characters used as prose punctuation. Strict bans them all,
    # including en dash ranges, which strict writes with "to". Other
    # profiles allow ordinary use and warn only on density: three or
    # more dashes, or at least one per 100 words.
    dash_hits = Counter()
    dash_at = {}
    for match in re.finditer(r"\u2014|\u2013| -- ", structural):
        token = match.group(0)
        if token == "\u2013":
            before = structural[match.start() - 1:match.start()]
            after = structural[match.end():match.end() + 1]
            if profile != "strict" and before.isdigit() and after.isdigit():
                continue
        line = line_of(structural, match.start())
        dash_hits[line] += 1
        dash_at.setdefault(line, match.start())
    total_dashes = sum(dash_hits.values())
    if profile == "strict" or (total_dashes >= 3 and
            (density(total_dashes) >= 1.0 or total_dashes >= 6)):
        for line in sorted(dash_hits):
            if profile == "strict":
                message = ("%d banned dash character(s) on this line; the "
                           "strict profile bans them, so use a comma, colon, "
                           "full stop or brackets" % dash_hits[line])
            else:
                message = ("%d dash character(s) on this line; dashes are "
                           "carrying clause after clause, so name some of "
                           "the links instead" % dash_hits[line])
            add("banned-dash", line, message, dash_at[line])

    # Semicolon rerouting: density, not a single honest semicolon.
    semis = [m.start() for m in re.finditer(r";", vocab)]
    if len(semis) >= limits["semicolons"] and density(len(semis)) >= 0.8:
        add("semicolon-density", line_of(vocab, semis[0]),
            "%d semicolons (%.1f per 100 words); most are commas or full "
            "stops in disguise" % (len(semis), density(len(semis))), semis[0])

    # Stock AI vocabulary and phrases, outside quotes and code.
    low = vocab.lower()
    phrase_spans = []
    for phrase in STOCK_PHRASES:
        start = 0
        while True:
            at = low.find(phrase, start)
            if at < 0:
                break
            phrase_spans.append((at, at + len(phrase)))
            add("stock-vocabulary", line_of(vocab, at),
                "stock phrase: %s" % phrase, at)
            start = at + len(phrase)
    for word in STOCK_WORDS:
        for match in re.finditer(r"\b" + re.escape(word) + r"\b", low):
            if any(start <= match.start() < end for start, end in phrase_spans):
                continue
            add("stock-vocabulary", line_of(vocab, match.start()),
                "stock word: %s" % word, match.start())

    # Filler transitions at sentence starts.
    transition_hits = []
    for line, sent, _ in sents:
        first = sent.lower()
        for phrase in FILLER_TRANSITIONS:
            if first.startswith(phrase + ",") or first.startswith(phrase + " "):
                transition_hits.append((line, phrase))
                break
    if len(transition_hits) >= limits["transitions"]:
        for line, phrase in transition_hits:
            add("filler-transition", line,
                "sentence opens with filler transition: %s" % phrase)

    # Pause-and-point lines, contrast staging, restating closers, residue.
    for pattern in PAUSE_AND_POINT:
        for match in re.finditer(pattern, vocab, flags=re.I | re.M):
            add("pause-and-point", line_of(vocab, match.start()),
                "pause-and-point staging: %s" % match.group(0).strip()[:50],
                match.start())
    for pattern in CONTRAST_STAGING:
        for match in re.finditer(pattern, vocab, flags=re.I):
            add("contrast-staging", line_of(vocab, match.start()),
                "not-X-but-Y contrast staging: %s"
                % " ".join(match.group(0).split())[:60], match.start())
    for phrase in RESTATING_CLOSERS:
        for match in re.finditer(r"(?im)(?:^|[.!?]\s+|\n)\s*"
                                 + re.escape(phrase) + r"\b", vocab):
            at = match.end() - len(phrase)
            add("restating-closer", line_of(vocab, at),
                "restating closer: %s" % phrase, at)
    for phrase in CHAT_RESIDUE:
        start = 0
        while True:
            at = low.find(phrase, start)
            if at < 0:
                break
            add("chat-residue", line_of(vocab, at),
                "chat residue left in the text: %s" % phrase, at)
            start = at + len(phrase)

    # Stock closers and meta openings.
    for phrase in STOCK_CLOSERS:
        start = 0
        while True:
            at = low.find(phrase, start)
            if at < 0:
                break
            add("stock-closer", line_of(vocab, at),
                "stock closer: %s; rewrite it plainly from its ledger "
                "entry or cut it" % phrase, at)
            start = at + len(phrase)
    for pattern in STOCK_CLOSER_PATTERNS:
        for match in re.finditer(pattern, vocab, flags=re.I):
            add("stock-closer", line_of(vocab, match.start()),
                "stock closer: %s; rewrite it plainly from its ledger "
                "entry or cut it"
                % " ".join(match.group(0).split())[:60], match.start())
    for pattern in META_OPENINGS:
        for match in re.finditer(pattern, vocab):
            add("meta-opening", line_of(vocab, match.start()),
                "meta opening announces the letter; lead with the "
                "decision, answer, ask, or apology object", match.start())

    # Bold-label starts and decorative emoji headings (structure, so
    # quotes are not masked here, but code still is).
    for match in re.finditer(
            r"(?m)(?:^|[.!?]\s+)[ \t]*(?:[-*+]\s*)?\*\*[^*\n]{1,60}?(?:\*\*[ \t]*[:.]|[:.][ \t]*\*\*)",
            structural):
        add("bold-label-start", line_of(structural, match.start()),
            "line opens with a bold label; fold it into a plain sentence",
            match.start())
    for number, raw_line in enumerate(structural.split("\n"), start=1):
        stripped = raw_line.strip()
        is_heading = stripped.startswith("#")
        starts_emoji = bool(EMOJI_RE.match(stripped))
        if EMOJI_RE.search(raw_line) and (
                is_heading or (starts_emoji and len(stripped.split()) <= 8
                               and not stripped.endswith("."))):
            add("emoji-heading", number,
                "decorative emoji in a heading; drop it or keep it in body text")

    # Sentence length. The technical profile borrows ASD-STE100
    # style limits: one instruction per sentence at 20 words, one
    # topic per descriptive sentence at 25. Warn only, and only in
    # technical. Official writing and email about a technical topic
    # run under work and never take these flags. Other profiles keep
    # one generic guard against a runaway sentence.
    lengths = [len(WORD_RE.findall(sent)) for _, sent, _ in sents]
    if profile == "technical":
        for (line, sent, is_list), length in zip(sents, lengths):
            first = WORD_RE.findall(sent.lower())
            instruction = is_list or (first and first[0] in IMPERATIVES)
            limit = 20 if instruction else 25
            if length > limit:
                kind = "instruction" if instruction else "description"
                add("technical-sentence-length", line,
                    "%s sentence is %d words; technical limit is %d. "
                    "Split it, unless accuracy needs the length"
                    % (kind, length, limit))
        for match in PASSIVE_RE.finditer(vocab):
            add("technical-passive", line_of(vocab, match.start()),
                "passive voice: %s; name the actor where the reader "
                "must know who acts, keep it where the actor is "
                "unknown" % " ".join(match.group(0).split()),
                match.start())
        # One topic per paragraph, at most six sentences. Headings,
        # tables, and list blocks are structure, not paragraphs.
        block, block_line = [], 1
        for number, raw_line in enumerate(
                vocab.split("\n") + [""], start=1):
            if raw_line.strip():
                if not block:
                    block_line = number
                block.append(raw_line)
                continue
            if block:
                text_block = "\n".join(block).strip()
                if not text_block.startswith(("#", "|")) and not all(
                        re.match(r"\s*(?:[-*+]|\d+[.)])\s", item)
                        for item in block):
                    count = len(sentences(text_block))
                    if count > 6:
                        add("technical-paragraph-length", block_line,
                            "paragraph has %d sentences; technical "
                            "limit is 6, one topic per paragraph"
                            % count)
                block = []
    else:
        for (line, sent, _), length in zip(sents, lengths):
            if length > 50:
                add("sentence-length", line,
                    "sentence is %d words; split it" % length)
    if len(lengths) >= 6:
        median = statistics.median(lengths)
        in_band = sum(1 for n in lengths if abs(n - median) <= 5)
        share = in_band / len(lengths)
        if share >= 0.75 and statistics.pstdev(lengths) <= 4.0:
            add("sentence-uniformity", sents[0][0],
                "%d sentences, mean %.1f words, %.0f%% within 5 words of "
                "the median; vary the rhythm"
                % (len(lengths), statistics.mean(lengths), share * 100))

    # Repeated sentence openers.
    openers = []
    for line, sent, _ in sents:
        found_words = WORD_RE.findall(sent.lower())
        if found_words:
            openers.append((line, found_words[0]))
    if len(openers) >= 5:
        top_word, top_count = Counter(w for _, w in openers).most_common(1)[0]
        consecutive = any(
            openers[i][1] == openers[i + 1][1] == openers[i + 2][1]
            for i in range(len(openers) - 2))
        if (top_count >= 3 and top_count / len(openers) >= 0.4) or consecutive:
            add("repeated-openers", openers[0][0],
                "%d of %d sentences open with '%s'; vary the openings"
                % (top_count, len(openers), top_word))

    # Triad density: Oxford-style three-part lists, counted, not banned.
    triads = [m.start() for m in re.finditer(
        r"\b[\w-]+,\s+[\w-]+(?:\s+[\w-]+)?,\s+(?:and|or)\s+[\w-]+", vocab)]
    if len(triads) >= limits["triads"] and (
            density(len(triads)) >= 0.8 or len(triads) >= 6):
        add("triad-density", line_of(vocab, triads[0]),
            "%d three-part lists (%.1f per 100 words); keep the ones that "
            "earn their place" % (len(triads), density(len(triads))), triads[0])

    # Stacked qualifiers and hedges inside one sentence. A single hedge
    # can carry a real commitment or caveat, so it is never flagged alone.
    for line, sent, _ in sents:
        sent_low = " " + sent.lower() + " "
        hits = [h for h in HEDGES
                if re.search(r"\b" + re.escape(h) + r"\b", sent_low)]
        if len(hits) >= 2:
            add("stacked-hedges", line,
                "stacked qualifiers or hedges: %s" % ", ".join(hits))

    # Exclamation overuse, by count and density.
    bangs = [m.start() for m in re.finditer(r"!", structural)]
    if len(bangs) >= limits["exclamations"] and (
            density(len(bangs)) >= 0.5 or len(bangs) >= 5):
        add("exclamation-overuse", line_of(structural, bangs[0]),
            "%d exclamation marks (%.1f per 100 words)"
            % (len(bangs), density(len(bangs))), bangs[0])

    # Stock enthusiasm opener at a paragraph start.
    for pattern in ENTHUSIASM_OPENERS:
        for match in re.finditer(pattern, vocab):
            add("stock-enthusiasm-opener", line_of(vocab, match.start()),
                "stock enthusiasm opener: %s; open with the fit or the "
                "proof instead" % " ".join(match.group(0).split())[:60],
                match.start())

    # Trait cluster with no number or example in the same paragraph.
    for para in re.split(r"\n\s*\n", vocab):
        para_low = para.lower()
        if re.search(r"\d", para) or any(m in para_low
                                         for m in EVIDENCE_MARKERS):
            continue
        for line, sent, _ in sentences(para):
            sent_low = sent.lower()
            traits = [t for t in TRAIT_WORDS
                      if re.search(r"\b" + re.escape(t) + r"\b", sent_low)]
            if len(traits) >= 3:
                at = vocab.find(sent[:40])
                add("trait-without-evidence",
                    line_of(vocab, at) if at >= 0 else 1,
                    "trait cluster with no number or example nearby: %s; "
                    "show the proof or cut the claim" % ", ".join(traits),
                    at if at >= 0 else None)


    # Genre flags, warn only. Quoted examples are masked in vocab, so a
    # passage discussing a formula is not charged with using it.
    for pattern in CEREMONIAL_OPENERS:
        for match in re.finditer(pattern, vocab, flags=re.I):
            add("ceremonial-opener", line_of(vocab, match.start()),
                "ceremonial opener delays the point and wastes the "
                "preview line: %s" % match.group(0), match.start())
    for pattern in WIND_UP_OPENERS:
        for match in re.finditer(r"(?im)^[ \t]*" + pattern + r"\b",
                                 vocab):
            at = match.end() - len(match.group(0).strip().split(" that")[0])
            add("wind-up-opener", line_of(vocab, match.start()),
                "wind-up opener announces instead of stating: %s; put "
                "the decision or fact first"
                % " ".join(match.group(0).split())[-60:], match.start())

    # Vague or long subject, only where a Subject line is present. A
    # specific subject names topic and action near seven words, so the
    # whole ask survives a phone inbox. Subject words stay in their own
    # variable: reusing the body word list here once made the summary
    # report the subject count as the document count.
    has_subject = False
    for match in re.finditer(r"(?im)^[ \t]*subject:[ \t]*(.+)$", vocab):
        has_subject = True
        subject = match.group(1).strip().strip(".").lower()
        subject_words = WORD_RE.findall(subject)
        if subject in VAGUE_SUBJECTS or len(subject_words) <= 1 or any(
                phrase in subject for phrase in VAGUE_SUBJECT_PHRASES):
            add("vague-subject", line_of(vocab, match.start()),
                "subject names no topic or action: %s; frontload both, "
                "with a date where a reply date matters"
                % match.group(1).strip()[:60], match.start())
        if len(subject_words) > 9:
            add("long-subject", line_of(vocab, match.start()),
                "subject is %d words; aim near seven, topic and action "
                "frontloaded, short date where a reply date matters"
                % len(subject_words), match.start())

    # Stock closer triad: thanks for understanding, patience, and
    # partnership in one breath is counted stock warmth, not a warm
    # move toward one named thing. Two of the nouns can still be real.
    for match in re.finditer(r"thank(?:s| you) for\b[^.!?\n]*", low):
        span = match.group(0)
        if all(noun in span for noun in
               ("understanding", "patience", "partnership")):
            add("stock-closer-triad", line_of(vocab, match.start()),
                "stock closer thanks the reader for understanding, "
                "patience, and partnership at once; keep one thanks "
                "for one named thing, or cut it", match.start())

    # Intensified apology in the first body sentence. Plain sorry at
    # source strength carries it; really, so, or sincerely stacked on
    # the opener reads as ceremony before the decision lands. A sorry
    # later in the piece is the writer's placement and stays quiet.
    body_units = [
        (line, sent) for line, sent, _ in sents
        if not re.match(r"(?i)subject:", sent)
        and not re.match(r"(?i)(?:hi|hello|dear)\b[^.!?]{0,40},?$", sent)]
    if body_units:
        line, first = body_units[0]
        if re.search(
                r"\b(?:really|so|very|truly|deeply|terribly|extremely|"
                r"sincerely)\s+(?:sorry|apolog\w+)\b"
                r"|\bapolog\w+\s+sincerely\b", first.lower()):
            add("intensified-apology-opener", line,
                "first line stacks an intensifier on the apology; "
                "lead with the decision where it can lead, and keep "
                "one plain sorry at source strength")

    # Long sentences in email shape, meaning a Subject line is present.
    # The pack splits over about 25 words; the checker warns past 30 so
    # ordinary long sentences in essays and letters stay quiet.
    if has_subject:
        for line, sent, _ in sents:
            if re.match(r"(?i)subject:", sent):
                continue
            length = len(WORD_RE.findall(sent))
            if length > 30:
                add("email-sentence-length", line,
                    "email sentence is %d words; split it near 25, "
                    "one fact per sentence" % length)

    # Repeated sorry. One clear apology where the source apologises is
    # enough; a stack usually means status and repair are missing.
    sorries = [m.start() for m in re.finditer(
        r"(?:^|[.!?]\s+)sorry\b|\b(?:i am|i'm|we are|we're) "
        r"(?:so |really |very )?sorry\b", low, flags=re.M)]
    if len(sorries) > 2:
        add("repeated-sorry", line_of(vocab, sorries[0]),
            "%d sorries; keep one at source strength and put the rest "
            "of the work into responsibility, repair, and update time"
            % len(sorries), sorries[0])

    # Resume bullets: duty openers and repeated opening verbs.
    # Consecutive bullet lines are one list, as under one role. Bullets
    # scattered through a document are structure, not a resume list.
    bullet_groups = []
    group = []
    for number, raw_line in enumerate(vocab.split("\n"), start=1):
        bullet = re.match(r"\s*(?:[-*+]|\d+[.)])\s+(.+)$", raw_line)
        if not bullet:
            # An indented line is a wrapped bullet continuing, not a
            # new list. Blank lines and flush prose end the list.
            if group and not re.match(r"[ \t]+\S", raw_line):
                bullet_groups.append(group)
                group = []
            continue
        body = bullet.group(1).strip()
        body_low = body.lower()
        if any(body_low.startswith(opener) for opener in DUTY_BULLET_OPENERS):
            add("duty-bullet-opener", number,
                "bullet opens with a duty label, not the work: %s; "
                "lead with the verb, scope, and result" % body[:60])
            continue
        first = WORD_RE.findall(body_low)
        if first and first[0] not in (
                "protect", "traps", "the", "a", "an", "it", "no", "if",
                "this", "that", "you", "we", "i", "when", "where", "for",
                "in", "on", "to", "with", "and", "or", "but", "not"):
            group.append((number, first[0]))
    if group:
        bullet_groups.append(group)
    for group in bullet_groups:
        for verb, count in Counter(v for _, v in group).items():
            if count >= 3:
                line = next(n for n, v in group if v == verb)
                add("repeated-bullet-verbs", line,
                    "%d bullets in one list open with '%s'; vary the verb "
                    "to match the work, at true ownership strength"
                    % (count, verb))

    # Trait stack in a summary or objective section, even beside a
    # number elsewhere: the summary itself must carry proof.
    for match in re.finditer(
            r"(?im)^[ \t#]*(?:summary|profile|personal statement|objective)"
            r"[ \t]*:?[ \t]*$", vocab):
        rest = vocab[match.end():match.end() + 700].strip()
        section = rest.split("\n\n", 1)[0].lower()
        traits = [word for word in TRAIT_WORDS
                  if re.search(r"\b" + re.escape(word) + r"\b", section)]
        if len(traits) >= 3:
            add("summary-trait-stack", line_of(vocab, match.start()),
                "summary stacks traits with no proof in the summary "
                "itself: %s; show role, stage, and a proven result"
                % ", ".join(traits), match.start())

    # Bare numeric date that reads two ways across borders. A part over
    # 12 settles the order, and a full month name settles it too, so
    # only the truly ambiguous form warns. Never auto-rewritten.
    for match in re.finditer(
            r"\b(\d{1,2})[/.](\d{1,2})[/.](\d{2,4})\b", vocab):
        first, second = int(match.group(1)), int(match.group(2))
        if 1 <= first <= 12 and 1 <= second <= 12 and first != second:
            add("ambiguous-numeric-date", line_of(vocab, match.start()),
                "numeric date %s reads day first in some countries and "
                "month first in others; write the month in words if "
                "the reader may differ" % match.group(0), match.start())

    # Salutation and close as a matched pair. Systems differ, so this
    # warns for a writer check of country and form, never a rewrite.
    greeting = re.search(r"(?im)^[ \t]*dear\s+([^,\n:]{1,40})[, :]", vocab)
    close = re.search(r"(?im)^[ \t]*yours\s+(sincerely|faithfully)\b", vocab)
    if greeting and close:
        name = greeting.group(1).strip().lower()
        unnamed = name in ("sir", "madam", "sir or madam", "madam or sir",
                           "hiring manager", "hiring team")
        if unnamed and close.group(1).lower() == "sincerely":
            add("salutation-close-mismatch", line_of(vocab, close.start()),
                "unnamed greeting with Yours sincerely; in systems that "
                "pair them, unnamed takes Yours faithfully. Check the "
                "country and form", close.start())
        elif not unnamed and close.group(1).lower() == "faithfully":
            add("salutation-close-mismatch", line_of(vocab, close.start()),
                "named greeting with Yours faithfully; in systems that "
                "pair them, a named person takes Yours sincerely. Check "
                "the country and form", close.start())

    # Email ethos: coldness, stock warmth, core length, register.
    # Scoped to email or official shape (a Subject line, or a greeting
    # with a sign-off) so essays and cards stay quiet. Core words are
    # the body alone: subject, greeting, sign-off and the name under
    # it do not count toward the band.
    ethos_greeting = GREETING_RE.search(vocab)
    ethos_signoff = SIGNOFF_RE.search(vocab)
    email_shape = has_subject or bool(ethos_greeting and ethos_signoff)
    if email_shape:
        core_lines = []
        signoff_line = line_of(vocab, ethos_signoff.start()) \
            if ethos_signoff else -1
        for number, raw_line in enumerate(vocab.split("\n"), start=1):
            if re.match(r"(?i)[ \t]*subject:", raw_line):
                continue
            if number == signoff_line:
                continue
            if number == signoff_line + 1 and \
                    len(WORD_RE.findall(raw_line)) <= 3 and \
                    "." not in raw_line:
                continue  # the name under the sign-off
            if ethos_greeting and number == line_of(
                    vocab, ethos_greeting.start()):
                # Drop the greeting, keep any body sharing its line.
                raw_line = raw_line[GREETING_RE.search(raw_line).end():]
            core_lines.append(raw_line)
        core_text = "\n".join(core_lines)
        core_words = len(WORD_RE.findall(core_text))
        shape_line = line_of(vocab, (ethos_greeting or ethos_signoff
                                     ).start()) if ethos_greeting \
            or ethos_signoff else 1

        # No coldness pressure where the lock negates both main
        # entailed moves, thanks and apology.
        if core_words >= 50 and not {"thanks", "apology"}.issubset(
                forbidden_warm) and not WARM_MOVE.search(
                core_text + " " + (ethos_signoff.group(1)
                                   if ethos_signoff else "")):
            add("email-coldness", shape_line,
                "%d core words with no warm move (thanks, sorry, "
                "welcome, please, or the like); tone lands colder "
                "than meant, so make warmth the source already has "
                "legible and never invent it" % core_words)

        for pattern in STOCK_WARMTH:
            for match in re.finditer(pattern, vocab, flags=re.I):
                add("stock-warmth", line_of(vocab, match.start()),
                    "stock warmth fits any reader: %s; keep one warm "
                    "move for one named thing, or cut it"
                    % " ".join(match.group(0).split())[:60],
                    match.start())
        contact_detail = re.search(
            r"[\w.+-]+@[\w-]+\.[\w.]+|\+?\d[\d ()-]{6,}\d", vocab)
        if not contact_detail:
            for match in re.finditer(HESITATE_LINE, vocab, flags=re.I):
                add("stock-warmth", line_of(vocab, match.start()),
                    "stock warmth with no contact detail near it: %s; "
                    "give the detail or cut the line"
                    % " ".join(match.group(0).split())[:60],
                    match.start())

        # Completeness overrun is an email band, so it needs the
        # Subject line that marks email shape. A long official letter
        # without one is not charged with an email length.
        if has_subject and core_words > 125:
            add("email-length-overrun", shape_line,
                "%d core words, over the 50 to 125 warm work mail "
                "band; cut gloss, restatement, and stock warmth "
                "first, never a locked fact or warm move. Long mail "
                "earns length with structure and a reason"
                % core_words)

        if ethos_greeting and ethos_signoff:
            greeting_text = " ".join(ethos_greeting.group(1).split())
            greeting_words = greeting_text.lower().split()
            signoff_text = ethos_signoff.group(1).lower()
            casual_greeting = greeting_words[0] in ("hi", "hey")
            formal_greeting = greeting_words[0] == "dear" and \
                len(greeting_words) > 1 and \
                greeting_words[1].strip(".") in FORMAL_TITLES
            formal_signoff = signoff_text in (
                "warm regards", "yours sincerely", "yours faithfully",
                "respectfully")
            casual_signoff = signoff_text in (
                "cheers", "thanks", "thank you", "best", "talk soon",
                "see you soon", "take care", "all the best")
            if (casual_greeting and formal_signoff) or \
                    (formal_greeting and casual_signoff):
                add("register-mismatch",
                    line_of(vocab, ethos_signoff.start()),
                    "greeting '%s' and sign-off '%s' sit in different "
                    "registers; keep greeting, sign-off, titles and "
                    "directness in one politeness bundle"
                    % (greeting_text, ethos_signoff.group(1)),
                    ethos_signoff.start())

    # Paragraph length uniformity: four or more full paragraphs landing
    # at near the same length reads as rhythm by rule. Short greetings,
    # sign-offs, headings and lists are not counted.
    para_lengths = []
    for para in re.split(r"\n\s*\n", vocab):
        stripped = para.strip()
        if not stripped or stripped.startswith(("#", "|", "-", "*", "+")):
            continue
        count = len(WORD_RE.findall(stripped))
        if count >= 8:
            para_lengths.append(count)
    if len(para_lengths) >= 4:
        mean = statistics.mean(para_lengths)
        spread = max(para_lengths) - min(para_lengths)
        if statistics.pstdev(para_lengths) / mean <= 0.12 and \
                spread <= max(6, 0.25 * mean):
            add("paragraph-uniformity", 1,
                "%d paragraphs all land near %d words; let paragraph "
                "length follow the job each one does"
                % (len(para_lengths), round(mean)))

    findings.sort(key=lambda f: (f["line"], f["check"], f["message"]))
    stats = {
        "words": len(words),
        "sentences": len(sents),
        "errors": sum(1 for f in findings if f["severity"] == "error"),
        "warnings": sum(1 for f in findings if f["severity"] == "warning"),
        "banned_dashes": sum(dash_hits.values()),
    }
    return findings, stats


HELP_EPILOG = """\
Profiles:
  work       Default. Commitments-safe: style findings are warnings,
             one filler transition or one hedge is never flagged, and
             only chat residue is an error, so a check never pressures
             a writer to soften a date, price or promise. Dashes warn
             only when they carry clause after clause.
  voice      For writers whose own sample sets the register. Dash
             density warns; ordinary dash use is quiet. Other checks
             still apply.
  technical  Technical writing only: manuals, setup steps,
             runbooks, API and code docs, error text, specs, test
             steps, and safety instructions, where a reader follows
             the text to do or verify a task. ASD-STE100 style
             limits, borrowed, not official ASD-STE100 compliance
             and not its approved dictionary. Warn only: an
             instruction over 20 words, a description over 25, a
             passive, a paragraph over six sentences. A sentence
             counts as an instruction when it is a list item or
             opens with an imperative verb. An email about an
             outage is official writing and takes the work profile.
             The runbook for the outage takes this one. Dash
             density warns.
  strict     Opt-in. Banned dash characters are errors (zero-count
             gate, ranges written with "to") and density thresholds
             are lowest. Pick it only where a zero-count rule is
             your own house style.

Exit codes: 0 clean, 1 warnings only, 2 errors (or an unreadable file).

Limits, stated plainly:
  Code blocks, inline code, URLs and link targets are ignored by every
  check. Double-quoted spans are ignored by vocabulary checks, so a
  quoted tell is not charged to the writer. Single quotes are not
  treated as quotation, because apostrophes make them unreliable.
  A warm move passed with --forbid-warm is a lock-card negation and
  errors in every profile. Without that flag the checker cannot know
  a move was negated, so ordinary thanks or sorry stays quiet.
  Email and official shape flags (coldness, stock warmth, core
  length over the band, greeting and sign-off register) warn in
  every profile and never error. Technical ASD-STE100 style flags
  fire in the technical profile only, never on work, voice, or
  strict text, so official writing and email are never charged
  with them. Checking synonym rotation is skipped: one word, one
  meaning is a rule for the writer, and a script cannot tell two
  words for one thing from two defined terms without guessing, so
  it would flag correct text. The passive check is a be verb plus
  a participle, so a plain state can warn and a get passive can
  pass. Both are prompts to look, never verdicts.
  Density checks (semicolons, triads, exclamations) need repeat hits,
  so one natural instance stays quiet. Triads are counted only in the
  Oxford form (a, b, and c). Sentence splitting is mechanical and can
  misread abbreviations. This checker flags patterns; it does not
  detect authorship and it never rewrites text.
"""


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="check.py",
        description="Flag AI writing tells in prose, with line numbers.",
        epilog=HELP_EPILOG,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--profile", choices=PROFILES,
                        default=DEFAULT_PROFILE,
                        help="severity profile (default: work; strict is "
                             "the opt-in dash ban)")
    parser.add_argument("--forbid-warm", action="append", default=[],
                        choices=WARM_KINDS, metavar="kind",
                        help="warm move the lock card negates; repeat "
                             "for each kind (thanks, apology, greeting, "
                             "well-wish). A hit is an error")
    parser.add_argument("--json", action="store_true",
                        help="print a machine-readable JSON report")
    parser.add_argument("files", nargs="*", metavar="file",
                        help="files to check; use - or no file for stdin")
    args = parser.parse_args(argv)

    names = args.files or ["-"]
    results = []
    worst = 0
    for name in names:
        try:
            if name == "-":
                text = sys.stdin.read()
            else:
                with open(name, encoding="utf-8") as handle:
                    text = handle.read()
        except OSError as exc:
            results.append({"file": name, "error": str(exc),
                            "findings": [], "summary": {}})
            worst = 2
            continue
        findings, stats = check_text(text, args.profile, args.forbid_warm)
        results.append({"file": name, "findings": findings, "summary": stats})
        if stats["errors"]:
            worst = max(worst, 2)
        elif stats["warnings"]:
            worst = max(worst, 1)

    totals = {
        "errors": sum(r["summary"].get("errors", 0) for r in results),
        "warnings": sum(r["summary"].get("warnings", 0) for r in results),
        "files": len(results),
    }
    if args.json:
        print(json.dumps({"profile": args.profile, "forbidden_warm": args.forbid_warm,
                          "files": results,
                          "summary": totals}, indent=2))
    else:
        for result in results:
            if "error" in result:
                print("%s: error: %s" % (result["file"], result["error"]),
                      file=sys.stderr)
                continue
            for finding in result["findings"]:
                print("%s:%d: %s [%s] %s" % (
                    result["file"], finding["line"], finding["severity"],
                    finding["check"], finding["message"]))
            stats = result["summary"]
            print("%s: %d error(s), %d warning(s), %d words, %d sentences"
                  % (result["file"], stats["errors"], stats["warnings"],
                     stats["words"], stats["sentences"]))
        if totals["errors"] == 0 and totals["warnings"] == 0 and worst == 0:
            print("clean: no findings under the %s profile" % args.profile)
    return worst


if __name__ == "__main__":
    sys.exit(main())
