# Tell lists for the mechanical sweep

These lists feed the mechanical sweep in `SKILL.md` and any checker script
that ships with this skill. They are a floor, not a verdict. One hit is
weak evidence. Several hits in one passage are the tell, and a cluster
means the passage needs rewriting, not word swaps.

How to read this file, for people and for scripts:

- Each list sits under its own heading. Each entry is one bullet with the
  term in backticks, one term per line, so a script can parse headings and
  bullets without guessing.
- Matching is case-insensitive and on word boundaries. A phrase entry
  matches the whole phrase. Entries with a trailing ellipsis match the
  words before it and whatever follows in the same sentence.
- Leave a listed term alone inside a direct quotation, a title, a proper
  name, code, a link target, or a passage that discusses the term rather
  than uses it.
- Word habits change with every model release. Treat these lists as
  perishable and the structural patterns in `references/patterns.md` as
  the durable part.

## Banned characters by profile

- `U+2014` em dash: banned only in the opt-in strict profile, where
  zero is the gate. In work, voice, and technical it is ordinary
  punctuation. Only density is guidance there: dashes carrying clause
  after clause earn a warning, and in voice the sample rate is the
  guide, matched and never exceeded.
- `U+2013` en dash: banned only in strict, including in numeric
  ranges, which strict writes with "to". Other profiles keep the
  writer's own range style. Inside direct quotations, code, and data,
  characters are copied exactly in every profile.

## Stock AI vocabulary

Words and phrases that cluster in model-written prose. A literal use can
stay: a real tapestry, a real landscape, a quiet room.

- `delve`
- `delving`
- `underscore`
- `underscores`
- `underscoring`
- `tapestry`
- `rich tapestry`
- `pivotal`
- `crucial`
- `intricate`
- `intricacies`
- `landscape` (figurative use)
- `testament`
- `stands as a testament`
- `enduring`
- `vibrant`
- `meticulous`
- `meticulously`
- `bolster`
- `illuminate`
- `elucidate`
- `transcend`
- `intertwine`
- `interplay`
- `espouse`
- `exemplify`
- `underpin`
- `underpins`
- `synergy`
- `beacon`
- `symphony`
- `kaleidoscope`
- `myriad`
- `plethora`
- `advancements`
- `cutting-edge`
- `game-changing`
- `unparalleled`
- `commendable`
- `indelible`
- `poignant`
- `tireless`
- `unwavering`
- `unyielding`
- `timeless`
- `ever-evolving`
- `quietly` (when it adds mood, not fact)
- `showcase`
- `showcasing`
- `highlighting` (trailing rider use)
- `reflecting` (trailing rider use)
- `symbolizing`
- `shed light on`
- `grapple with`
- `navigate the complexities`
- `paving the way`
- `look no further`
- `a key takeaway`
- `in the realm of`
- `when it comes to`
- `plays a vital role`
- `plays a crucial role`
- `a wide range of`
- `a variety of`
- `it is important to note`
- `important to note`
- `worth noting`

## Filler transitions

Flag these at the start of a sentence. Mid-sentence uses are weaker
evidence. Plain but, so, and and are not on this list.

- `Additionally`
- `Furthermore`
- `Moreover`
- `However`
- `Importantly`
- `Critically`
- `Notably`
- `Ultimately`
- `Therefore`
- `Consequently`
- `Nevertheless`
- `Nonetheless`
- `In fact`
- `In conclusion`
- `In summary`
- `Lastly`
- `Finally` (when it announces structure, not time)
- `That said`
- `Needless to say`
- `In other words`
- `At the end of the day`
- `As we can see`
- `As mentioned earlier`
- `On the other hand` (when no real contrast follows)
- `First and foremost`
- `Last but not least`

## Pause-and-point phrases

Openers that announce the point instead of making it. Flag anywhere, and
treat a hit at the start of a paragraph as strong.

- `Here's the thing`
- `Here is the thing`
- `Here's what matters`
- `Here's what you need to know`
- `Here's why this matters`
- `Here's the kicker`
- `Here's the catch`
- `Let me be clear`
- `Let me explain`
- `Let's break it down`
- `Let's dive in`
- `Let's delve into`
- `What nobody tells you`
- `The part nobody tells you`
- `The real story is`
- `The truth is`
- `One thing trips people up`
- `Honestly?`
- `The best part: ...`
- `The secret: ...`
- `The bottom line: ...`
- `Key takeaway: ...`
- `at its core`
- `what really matters`
- `the deeper issue`
- `in today's fast-paced world`
- `in an ever-changing landscape`

## Chat residue

Wrapper text from an assistant reply that slipped into standalone writing.
Remove the wrapper, keep the content. A genuine request with a deadline
or condition is not residue.

- `Great question`
- `Certainly!`
- `Of course!`
- `Absolutely!`
- `You're absolutely right`
- `You are absolutely right`
- `I hope this helps`
- `I hope this email finds you well`
- `Let me know if you'd like`
- `Let me know if you would like`
- `Feel free to reach out`
- `Here's a revised version`
- `Here is a revised version`
- `Here's a summary`
- `Happy to help`
- `Glad to help`
- `As an AI`
- `As of my last update`
- `As of my knowledge cutoff`
- `Want me to go deeper`
- `Would you like me to`
- `Is there anything else`
- `Thanks for reaching out` (when no one reached out)

## Marketing words

Fine in an advertisement with a fact under them. A tell in support, HR,
legal, docs, and personal writing, and weak even in marketing when no
number, name, or mechanism follows.

- `empower`
- `empowering`
- `unlock`
- `unlocking`
- `elevate`
- `seamless`
- `seamlessly`
- `streamline`
- `streamlined`
- `revolutionize`
- `revolutionise`
- `supercharge`
- `harness the power of`
- `next-level`
- `best-in-class`
- `world-class`
- `robust` (figurative use)
- `game-changer`
- `take it to the next level`
- `we're thrilled to announce`
- `we are thrilled to announce`
- `we're excited to announce`
- `we are excited to announce`
- `thrilled to unveil`
- `proud to announce`
- `transform your` (when no mechanism follows)
- `journey` (for a product or process)
- `the landscape of`
- `breathtaking`
- `nestled in the heart of`
- `groundbreaking`
- `must-visit`
- `unbeatable`
- `effortless`
- `effortlessly`
- `powerful` (with no measure behind it)
- `significant` (with no number behind it)
- `significantly` (with no number behind it)

## Stock closers

Hard sweep fail in rewrite mode. One hit is enough, with no density test.
Rewrite the line plainly from the ledger entry it traces to, or cut it. A
stock closer with no ledger move behind it is cut, not reworded. The
thank-you entry matches when a noun list follows it, as in a thanks for
understanding, patience, and partnership in one breath.

- `journey` (as a closer for a product, service, or membership)
- `through our doors`
- `continued partnership`
- `continued dedication`
- `support you can rely on`
- `welcome the opportunity`
- `thank you for your understanding` (followed by a noun list)

## Restating and engagement closers

Endings that repeat the point or beg for a reaction. End on the last
concrete thing instead.

- `The bottom line`
- `Key takeaway`
- `That's the real win`
- `That is the real win`
- `That's the power of`
- `And that's why`
- `is the future`
- `The future is`
- `What do you think?`
- `Thoughts?`
- `Agree?`
- `Let that sink in`
- `Read that again`
- `Overall,` (as a closing summary opener)
- `Ultimately,` (as a closing summary opener)
- `In conclusion,`
- `TL;DR` (at the end of a short text)

## Filler hedges

Cut everywhere. One real qualifier carrying the certainty level stays.
The stack around it goes.

- `arguably`
- `it's worth noting`
- `it is worth noting`
- `it's important to note`
- `it could potentially`
- `could potentially`
- `might arguably`
- `it may be possible that`
- `to some extent`
- `in many ways`
- `I think maybe`
- `somewhat` (when it only softens)
- `relatively` (with no comparison behind it)
- `quite` (when it only softens)

## Op-ed attribution verbs

For a plain statement, use says, writes, found, or reports.

- `posits`
- `contends`
- `asserts`
- `maintains that`
- `concedes`
- `argues that` (for a plain statement)
- `claims that` (when the source is not in dispute)

## Structural checks for a checker script

Not word lists. Recorded here so the skill text and the checker agree on
what the sweep covers.

- Bold-label starts: a paragraph or bullet opening with bold text followed
  by a colon or a full stop. In rewrite mode one hit fails the sweep.
  Convert it to a plain heading or prose. Bold stays only on a warning,
  a step name, or a defined term.
- Sentence length band: the share of sentences within five words of the
  median length. A high share means uniform rhythm.
- Repeated openers: consecutive sentences opening with the same word,
  above all The, It, This, That, and You.
- Triad density: three-item lists and adjective or verb triads per
  hundred words.
- Semicolon rate: semicolons per thousand words, watched hardest in text
  where dashes were removed.
- Exclamation count: more than one in a piece is a flag outside personal
  and informal writing.
- Technical limits, technical profile only, warn only. ASD-STE100
  style borrowed, not official compliance: an instruction over 20
  words, a description over 25, a passive, a paragraph over six
  sentences. These flags never fire on work, voice, or strict text,
  so email and official writing take none of them. Synonym rotation
  is not checked: a script cannot tell two words for one thing from
  two defined terms without guessing, so one word, one meaning
  stays the writer's judgement.
