# Outreach YAML Schema

**Last updated:** 2026-07-25 (v2 added)

This document describes the schema for `outreach/professors/<school>.yaml` files, which power the `python3 main.py professor` subcommand in the Mailer repo.

## Overview

One YAML per school. Each YAML contains:

- A `common` block (reused across all profs in the school)
- A `professors` list (20 entries, one per prof in the dossier)

The Mailer `professor` subcommand reads this YAML, renders an 8-section email per prof using the common block + per-prof fields, and sends via Gmail-UI automation.

## Schema versions

The renderer supports **two schema versions**. v1 is the original; v2 is the per-prof customized format introduced for UT_Austin. They are distinguished per-prof by the presence of the `intro` + `alignment_template` fields.

| Version | Trigger | Used by | Body shape |
|---|---|---|---|
| **v1** (legacy) | Prof has `fit_pairs` but no `intro` | MIT, Stanford, CMU, Berkeley, Princeton, Harvard, etc. (35 schools) | 3 fit_pairs + common education/experience/reason + goals + 3-part ask |
| **v2** (per-prof customized) | Prof has `intro` + `alignment_template` | UT_Austin (20 profs) | per-prof intro + 3 template-aligned bullets + closing; **bold** + *italic* + bullets preserved |

The renderer auto-dispatches per prof. A single school YAML could mix v1 and v2 (not done yet), or a school could be all v2 (UT_Austin).

**v2 design rationale:** the user wanted 90% identical body across profs (shared via `common`) with only the research-area paragraph + paper/connection lines changing. The 3 alignment bullets are also shared, picked from `common.bullets_by_template[template]` — only the 4-5 sentence research paragraph is truly per-prof.

## File location

`outreach/professors/<school>.yaml`

Where `<school>` matches the directory name in `00_Colleges/professor/`.

Examples: `MIT.yaml`, `Stanford.yaml`, `CMU.yaml`, `UC_Berkeley.yaml`.

## Common block

```yaml
common:
  from:
    name: Harsh Kashyap
    email: harsh.kashyap@gmail.com
    links:
      - linkedin.com/in/harshkashyap
      - github.com/harsh23kashyap
      - harshkashyap.dev

  salutation: "Dear Professor {last_name},"

  signature: |
    Best,
    Harsh Kashyap
    B.E. CSE, Thapar Institute (CGPA 9.71/10)
    Incoming SDE II, Amazon (Jul 2026) · ex-Apple SWE (Dec 2023 – Jul 2026)
    NYU research under Prof. Dennis Shasha · vector retrieval and semantic search
    harsh.kashyap@gmail.com  ·  linkedin.com/in/harshkashyap

  education: |
    I graduated with a B.E. in Computer Science from Thapar Institute of
    Engineering & Technology in 2023 with a CGPA of 9.71/10, and did
    undergraduate research under Prof. Dennis Shasha at NYU on vector
    retrieval and semantic search.

  experience: |
    For the last two and a half years I have been a Software Engineer at
    Apple in Cupertino, where I built a RAG-style search system on
    Java/Spring Boot and Python backends and deployed 4-bit quantized LLMs
    on edge devices. I am joining Amazon as an SDE II in Austin in July
    2026, working on cloud-side AI infrastructure.

  reason_for_ms: |
    Two and a half years at Apple and an incoming Amazon SDE II role have
    given me strong production engineering in LLM and RAG systems, but I
    want the research methodology to push the field forward. I am
    targeting an MS (not a PhD) because I plan to return to industry, and
    I want 18-24 months of focused research training to make that next
    step.

  goals: |
    My goal is to build next-generation AI infrastructure: scalable
    retrieval, agentic RAG, and the serving stack that makes LLM
    applications production-grade. Your group's research agenda is the
    closest fit to where I want to take my career.

  ask: |
    I would value the chance to discuss three things: (a) whether you
    would be open to being named as a prospective advisor in my Statement
    of Purpose, (b) a 15-minute call in the next few weeks to discuss
    your group's current MS openings for 2026-27, and (c) any TA or RA
    availability in your group for the coming year.

  pacing:
    send_window: weekday 09:00-11:00 local_time
    delay_between_emails_min: 180
    max_per_day: 8
```

### Common field reference

| Field | Purpose |
|---|---|
| `from` | Sender identity, used for the "Best, ...Harsh" signature |
| `salutation` | Greeting template; `{last_name}` substituted with prof's surname |
| `signature` | 3-5 line signature block (literal block scalar, `\|`) |
| `education` | Section 3 of the email — Thapar + NYU (1-2 sentences) |
| `experience` | Section 4 — Apple + Amazon (2-3 sentences) |
| `reason_for_ms` | Section 5 — why MS not PhD (1-2 sentences) |
| `goals` | Section 7a — what you want to build (1-2 sentences) |
| `ask` | Section 7b — 3-part ask: (a) SOP-mention, (b) 15-min call, (c) TA/RA |
| `pacing` | Internal hints (not in email body); controls send window, delays |

## Professors block

```yaml
professors:
  - id: tim_kraska
    rank: 1
    tier: 1
    name: Tim Kraska
    title: Professor of EECS
    email: kraska@mit.edu
    lab_email: everest-info@csail.mit.edu
    response_likelihood: Very High

    subject: "Incoming Amazon SDE II — interested in DSAIL / Everest MS research"

    fit_pairs:
      - their_work: "Your A2rchi RAG framework, deployed at MIT courses (8.01, 8.511) and at CERN for particle physics support, with integrations into Piazza, Slack, Mattermost, and email."
        my_fit: "I built a RAG-style search system on Java/Spring Boot and Python at Apple, and deployed 4-bit quantized LLMs on edge. A2rchi is the production-grade version of the system I want to learn to build."

      - their_work: "The arc from \"The Case for Learned Index Structures\" (SIGMOD 2018, 1,584 citations) through Bao (SIGMOD 2021 Best Paper) to A2rchi and the Everest@CSAIL Large-Scale Retrieval workstream."
        my_fit: "I read the SIGMOD 2018 paper while implementing an indexing layer at Apple. It reshaped how I think about the systems/ML boundary."

      - their_work: "5+ years as Director of Applied Science at AWS, with your team's work directly informing Redshift's AI-driven scaling and the MDDL feature."
        my_fit: "I am joining Amazon as an SDE II in July 2026. Same engineering culture you came from."

    research_question: "How do you see the boundary between agentic data systems and traditional learned DBMS evolving over the next 5 years?"

    notes:
      - "Strongest possible industry tie — lead with Amazon"
      - "Send to kraska@mit.edu first; copy everest-info@csail.mit.edu for triage"
```

### Per-prof field reference

| Field | Required | Purpose |
|---|---|---|
| `id` | yes | Slug used for filenames and logs; lowercase, no spaces |
| `rank` | yes | Outreach priority (1 = highest); matches dossier `Outreach Priority` |
| `tier` | yes | 1 = Very High, 2 = High, 3 = other |
| `name` | yes | Full prof name; used to extract last name for salutation |
| `title` | yes | Current title (Prof / Assoc Prof / Asst Prof) |
| `email` | yes | Primary email (or `TBD` if unknown) |
| `lab_email` | no | Lab/group email for CC if applicable |
| `email_alt` | no | Alternate email (e.g. CSAIL alias) |
| `email_fallback` | no | Fallback email if primary doesn't reply |
| `contact_form` | no | URL to a contact form (e.g. omarkhattab.com) |
| `office` | no | Building + room |
| `phone` | no | Office phone |
| `response_likelihood` | yes | Very High / High / Medium-High / Medium / Low-Medium / Low |
| `subject` | yes | Subject line; mention prof's specific work |
| `fit_pairs` | yes | 2 or 3 bullet pairs (see below) |
| `research_question` | yes | 1 sharp question; use if they reply |
| `notes` | no | Internal hints for the user (not in email body) |

### fit_pairs structure

Each `fit_pairs` entry is `{their_work, my_fit}`:

- **`their_work`**: 1-3 sentences about a specific paper/award/project of the prof, with venue + year. Cite real facts from the dossier (§6/§7/§14).
- **`my_fit`**: 1-2 sentences connecting to a specific Harsh experience (Apple / Amazon / NYU).

**Quantity by tier:**
- Tier 1: 3 pairs
- Tier 2: 3 pairs
- Tier 3: 2 pairs

**Bullets are rendered as:**

```
* {their_work}
  My fit: {my_fit}
```

After the salutation and 3 prose sections (education, experience, reason_for_ms), the email has a "Three things stand out about your work, and why I think I'd fit:" intro followed by the bullets.

## Send summary block

```yaml
send_summary:
  total_profs: 20
  tier_1: 4
  tier_2: 4
  tier_3: 12
  emails_missing: 0
```

Auto-computed by the generator. Tracks how many profs need manual email lookup.

## Generated vs hand-tuned

- **MIT.yaml**: hand-crafted (Tier 1-2 fit_pairs were carefully extracted from the dossier and tied to specific Apple/Amazon/NYU experiences)
- **All others**: auto-generated by `outreach/scripts/generate_yaml.py` from the 22-section dossier markdown files

To regenerate a single school:
```bash
python3.11 outreach/scripts/generate_yaml.py --school Stanford --force
```

To regenerate all:
```bash
python3.11 outreach/scripts/generate_yaml.py --force
```

## Email body render order

1. Subject (from `professors[N].subject`)
2. Salutation (from `common.salutation` with `{last_name}` filled)
3. `common.education` (prose)
4. `common.experience` (prose)
5. `common.reason_for_ms` (prose)
6. "Three things stand out about your work, and why I think I'd fit:" (intro)
7. For each `fit_pairs` entry: `* {their_work}` then `  My fit: {my_fit}`
8. `common.goals` (prose)
9. `common.ask` (prose, 1 sentence with 3 sub-parts)
10. `common.signature` (prose, 3-5 lines)

No **bold** or markdown in **v1** body (per Databricks campaign lessons: Gmail compose Cmd+B broke the flow). Plain text only.

**v2** body preserves `**bold**`, `*italic*`, `__underline__`, and `__**bold+underline**__` markers. The renderer applies them as real formatting via Cmd+B / Cmd+I / Cmd+U in Gmail's rich-text compose — see the v2 section above.

## Tiers

| Tier | Response Likelihood | Send Order | Example |
|---|---|---|---|
| 1 | Very High | This week (Mon-Wed, 9-11 AM, 3-4 profs) | Kraska, Khattab, Han, Madden |
| 2 | High | Within 2 weeks | Belay, Alizadeh, Kim, Delimitrou |
| 3 | Medium to Low-Medium | If time allows (2-3 per day max) | Andreas, Jaakkola, Karger, ... |

The `python3 main.py professor --tier N` flag filters to a specific tier for staged sending.

## Naming conventions

- **id**: lowercase, no spaces, alphanumeric + underscore. E.g. `tim_kraska`, `jonathan_ragan_kelley`, `javier_reyes`.
- **school** in filename: matches dossier dir name. Spaces in school names become underscores (e.g. `UC_Berkeley`, `UT_Austin`).
- **subject**: mention the prof's specific paper, project, or award. Avoid generic "your research".

## Examples

### Tier 1 (3 fit_pairs)
```yaml
- id: omar_khattab
  rank: 2
  tier: 1
  name: Omar Khattab
  title: Assistant Professor of EECS
  email: okhattab@mit.edu
  response_likelihood: Very High

  subject: "ColBERT-based RAG at Apple — interested in DSPy / PLAID MS research"

  fit_pairs:
    - their_work: "ColBERT's late-interaction paradigm (SIGIR 2020 Best Paper), ColBERTv2, and the PLAID engine for billion-token indices."
      my_fit: "I built a ColBERT-style retrieval layer on Java and Python at Apple. Late interaction is the foundation of the RAG pipelines I have shipped."

    - their_work: "DSPy (ICLR 2024 Spotlight) as the first declarative programming model for LM pipelines, plus the GEPA genetic-Pareto optimizer."
      my_fit: "DSPy is the abstraction I was missing when I was hand-tuning prompts on production Java and Python backends."

    - their_work: "Your Apple Scholars in AI/ML PhD Fellowship during the PhD with Matei Zaharia and Christopher Potts at Stanford."
      my_fit: "I was a Software Engineer at Apple for 2.5 years. The Apple Scholars thread connects us directly."

  research_question: "Does inference-time scaling (RLMs) fundamentally change the cost structure of LLM applications?"

  notes:
    - "Mention Apple Scholars as personal anchor (not name-dropping)"
    - "Building a NEW group — being early is a big advantage"
```

### Tier 3 (2 fit_pairs)
```yaml
- id: michael_carbin
  rank: 19
  tier: 3
  name: Michael Carbin
  title: Associate Professor of EECS
  email: mcarbin@csail.mit.edu
  response_likelihood: Low-Medium

  subject: "SDE @ Apple/Amazon — interested in differentiable programming MS research"

  fit_pairs:
    - their_work: "Differentiable programming for ML, plus program synthesis for ML pipelines and energy-aware computing."
      my_fit: "I have built ML systems in production. The PL+ML intersection is what I want to learn — the compiler and PL side of the ML stack I shipped."

    - their_work: "The ex-Microsoft Research background, the stochastic computing work on energy efficiency, and the PLDI/POPL/OOPSLA paper line."
      my_fit: "The ex-Microsoft Research background gives a production perspective I want to learn from."

  research_question: "What is the next differentiable programming direction, and is program synthesis the future of MLOps?"
```

## Mailer integration

The Mailer repo at `/Users/harshkashyap/Projects/Personal/Mailer/Mailer/` has a new `professor` subcommand that consumes these YAMLs:

```bash
# From Mailer/ directory
python3 main.py professor --yaml /path/to/MIT.yaml --preview --rows 2
python3 main.py professor --yaml /path/to/Stanford.yaml --tier 1
python3 main.py professor --yaml /path/to/MIT.yaml --prof "Tim Kraska"
python3 main.py professor --yaml /path/to/MIT.yaml --dry-run
python3 main.py professor --yaml /path/to/MIT.yaml --rows 4
```

See `cli/email/send_professor.py` for the implementation.

---

## v2 schema (per-prof customised, UT_Austin)

**When to use:** a school where the user wants 90% identical body across profs, with only the research-area paragraph + paper/connection lines varying. v2 also preserves **bold** and *italic* markdown markers so Gmail renders them in the compose box.

### Common block additions for v2

The v2 common block drops the legacy `education` / `experience` / `reason_for_ms` / `goals` / `ask` fields and replaces them with a 90%-shared body:

```yaml
common:
  from:                              # sender identity (unchanged from v1)
    name: Harsh Kashyap
    email: harsh.kashyap@gmail.com
    links: [...]

  salutation: "Dear Professor {last_name},"

  # 6-line signature (was 5 lines in v1)
  signature: |
    Harsh Kashyap
    Software Development Engineer II, Amazon
    Email: harsh.kashyap@gmail.com
    LinkedIn: https://linkedin.com/in/harsh-kashyap
    GitHub: https://github.com/Harsh23Kashyap
    Resume: https://drive.google.com/...

  # === v2 body sections (shared by all profs) ===
  hope_line: "**I hope you are doing well.**"          # **bold** preserved
  background: |                                          # Harsh's intro (Amazon/Apple/Thapar/MS)
    My name is Harsh Kashyap, and I am currently a ...
  closing: |                                             # "Given the overlap between your group's research..."
    Given the overlap between your group's research ...
  resume_prompt: |                                       # "I have attached my resume..." paragraph
    I have attached my resume for your reference. If the attachment does not come through, you may also view it here:

    Resume: https://drive.google.com/...
  thank_you: "**Thank you very much for your time ...**"  # **bold** preserved
  sign_off: "**Best regards,**"                          # **bold** preserved

  # 8 alignment-template bullet sets — shared by all profs at that template
  bullets_by_template:
    ml_systems:
      - "Research lies at the intersection of machine learning and systems"
      - "Built retrieval systems, optimized large-scale data processing, and deployed AI-powered platforms across projects at *NYU*, *Apple*, and the *University of Edinburgh*"
      - "These experiences strengthened my interest in efficient ML infrastructure, scalable training and inference systems, and production AI platforms"
    computer_vision:
      - "Broader interests include machine learning and computer vision"
      - "Academic and industrial experience has given me a strong foundation in deploying ML systems at scale"
      - "Excited by opportunities to apply these techniques to visual understanding and multimodal learning"
    genai_llms:        [3 bullets]
    networking:        [3 bullets]
    systems_distributed: [3 bullets]
    databases:         [3 bullets]
    se_pl:             [3 bullets]
    security:          [3 bullets]

  pacing: { send_window, delay_between_emails_min, max_per_day }
```

### v2 per-prof fields

```yaml
professors:
  - id: adam_r_klivans
    rank: 1
    tier: 1                       # 1-4 = Tier 1, 5-10 = Tier 2, 11+ = Tier 3
    name: "Adam R. Klivans"
    title: "Professor of Computer Science; AAAI Fellow; co-creator of the Kernel Approximation Method"
    email: klivans@cs.utexas.edu
    response_likelihood: "Very High"

    # v2-specific
    alignment_template: ml_systems    # picks bullets from common.bullets_by_template.mlsystems

    subject: "*Prospective Fall 2027 MS Applicant – ML Theory + Hardness of Learning + Kernel Methods (UT Austin CS)*"

    intro: |                          # per-prof research paragraph (1 paper + 1 contribution + 1 thing liked)
      I recently came across your work on **ML theory and hardness of learning**. In particular, I found your paper/project on **Hardness of Learning Halfspaces with Massart Noise** especially interesting because ...

    # Optional: per-prof bullet override (default = common.bullets_by_template[alignment_template])
    # bullets:
    #   - "Custom bullet 1 with *italics*"
    #   - "Custom bullet 2"
    #   - "Custom bullet 3"

    research_question: "What is the most leveraged research direction from your ML theory work for the next 18-24 months?"

    notes:
      - "HAND-TUNED v2 — full body (alignment template: ml_systems)"
      - "Priority: #1 — THE ML theory + hardness of learning person at UT Austin; AAAI Fellow"
      - "Key hook: *Hardness of Learning Halfspaces with Massart Noise* (NeurIPS 2022, **1,000+ citations**) + Amazon Research Award"
      - "Send window: Tue–Thu morning US Central; allow 2-3 weeks for response"
```

### v2 alignment templates

8 buckets that map a prof to a bullet set. The mapping is set in `outreach/scripts/build_ut_austin_yaml.py::TEMPLATE_MAP`.

| # | Slug | Use for |
|---|---|---|
| 1 | `genai_llms` | NLP, hallucination in LLMs, RAG, agentic systems |
| 2 | `systems_distributed` | OS, distributed systems, verified systems, parallel computing |
| 3 | `databases` | DBMS, sampling-based query processing, ML+DB |
| 4 | `networking` | wireless, network verification, programmable networks, 5G |
| 5 | `ml_systems` | ML theory, MCMC, diffusion, robust stats, sparse Fourier, model compression |
| 6 | `se_pl` | compilers, programming languages, formal methods |
| 7 | `computer_vision` | CV, video, pose, embodied AI, robotics |
| 8 | `security` | systems security, hardware security, applied crypto |

### v2 email body render order

1. Subject (from `professors[N].subject`; may have `*...*` for italic)
2. Salutation (from `common.salutation` with `{last_name}` filled)
3. `common.hope_line` (prose with `**bold**`)
4. `common.background` (prose; Harsh's Amazon/Apple/Thapar/MS intro)
5. `professors[N].intro` (per-prof research paragraph with `**bold**` paper names and `*italic*` extensions)
6. 3 bullets from `professors[N].bullets` (if present) else `common.bullets_by_template[professors[N].alignment_template]`
7. `common.closing` (prose; "Given the overlap...")
8. `common.resume_prompt` (prose + resume URL)
9. `common.thank_you` (prose with `**bold**`)
10. `common.sign_off` (prose with `**bold**`)
11. `common.signature` (6-line block)

**Formatting notes:**
- `**text**` markers in the body → `find_and_type_body_field` calls `_type_formatted_body` which applies **Cmd+B** via `ActionChains` to render real bold in Gmail's rich-text compose
- `*text*` markers in the body → Cmd+I for real italic
- `__text__` markers in the body → Cmd+U for real underline
- `__**text**__` markers → both Cmd+B + Cmd+U for bold + underline
- `- ` bullets render as plain-text bullets (Gmail doesn't auto-render, but they're visible as text)
- The Subject field is plain text in Gmail and CANNOT render formatting — `_render_v2` strips all `**` / `*` / `__` markers from the subject before passing it to the Subject field
- The body is **cleared first** (`Cmd+A` + `Delete`) before any typing runs, so the user's saved Gmail signature ("Warmly, Harsh Kashyap," or similar) does NOT get prepended to the email
- The body field is focused via JS + `Cmd+Home` so the cursor is at position 0 before formatted typing starts

If `_type_formatted_body` fails (Gmail in plain-text mode, or Cmd+B blocked), the function returns `False` and the renderer falls back to `_try_innertext_body` (plain text only) — the body will then appear without any formatting but will still be clean.

### v2 vs v1 comparison

| Aspect | v1 | v2 |
|---|---|---|
| Body | 60% shared (common education/experience/reason) | 90% shared (common hope/background/closing/resume/thank_you/sig) |
| Per-prof variation | 3 fit_pairs (their_work + my_fit) | intro (1 research paragraph) + 3 template bullets |
| Bullets | per-prof hand-tuned | shared by alignment template (8 buckets) |
| Markdown in body | none (plain text only) | **bold** + *italic* + `- ` bullets |
| "Ask" paragraph | 3-part (SOP-mention + 15-min call + TA/RA) | implicit in closing ("would greatly appreciate the opportunity to discuss") |
| Hand-tuning burden | high (every bullet per prof) | low (only the 4-5 sentence intro per prof) |

### When to choose v1 vs v2

- **v1** when the user wants the 3-part ask (SOP-mention + 15-min call + TA/RA) explicit in the body, and has the bandwidth to hand-tune 3 fit_pairs per prof.
- **v2** when the user wants high volume (20+ profs/school) with low per-prof hand-tuning burden, and prefers the cleaner "Given the overlap..." closing to the 3-part ask.

For now: **35 schools use v1, 1 school (UT_Austin) uses v2.** New schools can opt into either.
