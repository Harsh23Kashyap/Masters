#!/usr/bin/env python3.11
"""
generate_yaml.py — generate per-school professor outreach YAMLs from dossier corpus.

For each school in 00_Colleges/professor/<school>/*, read each prof's
dossier and produce a YAML in outreach/professors/<school>.yaml that
matches the MIT.yaml schema.

Usage:
    python3.11 generate_yaml.py [--school <name>] [--force]
"""
import os
import re
import sys
import glob
import yaml
import argparse
from pathlib import Path

# -----------------------------------------------------------
# Paths
# -----------------------------------------------------------
ROOT = Path('/Users/harshkashyap/Projects/Personal/Documents/Masters')
DOSSIER_DIR = ROOT / '00_Colleges' / 'professor'
OUT_DIR = ROOT / 'outreach' / 'professors'
OUT_DIR.mkdir(parents=True, exist_ok=True)

# -----------------------------------------------------------
# Harsh's experience map — keyword → 1-line experience bullet
# Used to pick the most relevant Harsh experience for each prof.
# -----------------------------------------------------------
HARSH_FIT = {
    'awq':         "I deployed AWQ-based 4-bit LLM quantization on Apple edge devices.",
    'quantization':"I deployed 4-bit quantized LLMs (AWQ-based) on Apple edge devices.",
    'efficient':   "I deployed 4-bit quantized LLMs (AWQ-based) on Apple edge devices.",
    'rag':         "I built a RAG-style search system on Java/Spring Boot and Python at Apple.",
    'retrieval':   "I built a ColBERT-style retrieval layer on Java and Python at Apple.",
    'colbert':     "I built a ColBERT-style retrieval layer on Java and Python at Apple.",
    'ir':          "I built retrieval systems at Apple and did vector retrieval research at NYU under Prof. Dennis Shasha.",
    'dspy':        "DSPy is the abstraction I was missing when hand-tuning prompts on production Java and Python backends at Apple.",
    'nlp':         "I built RAG pipelines on Java and Python at Apple; did vector retrieval under Prof. Dennis Shasha at NYU.",
    'llm':         "I deployed LLM inference on Apple edge and on cloud; AWQ quantization on edge; RAG on Java/Python backends.",
    'language_model': "I deployed LLM inference on Apple edge and on cloud; AWQ quantization on edge.",
    'gpt':         "I deployed LLM inference on Apple edge and on cloud.",
    'transformer': "I deployed attention-based LLMs on Apple edge devices.",
    'attention':   "I deployed attention-based LLMs on Apple edge devices.",
    'embedding':   "I built vector retrieval systems at Apple and did vector retrieval research at NYU under Prof. Dennis Shasha.",
    'semantic':    "I built semantic search at Apple and did semantic-search research at NYU under Prof. Dennis Shasha.",
    'vector':      "I built vector retrieval systems at Apple and did vector retrieval research at NYU under Prof. Dennis Shasha.",
    'database':    "I built data pipelines on top of Redshift at Apple, and did indexing-layer work that drew on learned-index ideas.",
    'sql':         "I built data pipelines on top of Redshift at Apple, and did indexing-layer work that drew on learned-index ideas.",
    'data_system': "I built data pipelines on top of Redshift at Apple.",
    'data_science':"I built data pipelines at Apple.",
    'learned_index': "I implemented an indexing layer at Apple, which is what made me read the 'Case for Learned Index Structures' (SIGMOD 2018).",
    'index':       "I implemented an indexing layer at Apple, which is what made me read the 'Case for Learned Index Structures' (SIGMOD 2018).",
    'kernel':      "I dealt with Linux kernel limits and cloud-primitive constraints at Apple every day.",
    'os':          "I dealt with Linux kernel limits and cloud-primitive constraints at Apple every day.",
    'distributed': "I built distributed systems at Apple, and the cluster-scheduling work is directly relevant.",
    'systems':     "I dealt with Linux kernel limits and cloud-primitive constraints at Apple every day, and the AWS production-stack work I will join at Amazon is the next step.",
    'cloud':       "I dealt with cloud-primitive constraints at Apple, and am joining Amazon SDE II to work on cloud-side AI infrastructure.",
    'sde':         "I am an incoming Amazon SDE II in July 2026; production engineering is the through-line of my career so far.",
    'network':     "I used Linux kernel DCTCP at Apple every day, and the cloud-networking research is the layer I want to learn.",
    'tcp':         "I used Linux kernel DCTCP at Apple every day.",
    'congestion':  "I used Linux kernel DCTCP at Apple every day.",
    'datacenter':  "I used Linux kernel DCTCP at Apple, and am joining Amazon SDE II to work on cloud infrastructure.",
    'dctcp':       "I used Linux kernel DCTCP at Apple every day.",
    'wireless':    "I built distributed systems on top of mobile/cloud networking stacks at Apple.",
    'mobile':      "I built distributed systems on top of mobile/cloud networking stacks at Apple.",
    'security':    "I built systems at Apple where privacy is a core value, and want to learn the systems-and-cryptography side.",
    'privacy':     "I built systems at Apple where privacy is a core value, and want to learn the systems-and-cryptography side.",
    'cryptography': "I built systems at Apple where privacy is a core value.",
    'compiler':    "I built production backends on Java/Spring Boot and C++; the compiler-and-PL side is the rigour I want to add.",
    'pl':          "I built production backends on Java/Spring Boot and C++; the PL side is the rigour I want to add.",
    'programming_language': "I built production backends on Java/Spring Boot and C++.",
    'halide':      "Halide is in every photo editor I used at Apple.",
    'graphics':    "I built production systems on top of the rendering pipelines at Apple.",
    'vision':      "I built production systems on top of the vision pipelines at Apple.",
    'image':       "I built production systems on top of the image-processing pipelines at Apple.",
    'robot':       "I built production systems at Apple; the robotics systems-engineering side is the production-mindset work.",
    'reinforcement':"I built production RL-adjacent systems at Apple; want to learn the principled side.",
    'rl':          "I built production RL-adjacent systems at Apple.",
    'cluster':     "I dealt with cluster scheduling for LLM inference at Apple every day.",
    'scheduling':  "I dealt with cluster scheduling for LLM inference at Apple every day.",
    'serverless':  "I dealt with serverless and cloud-primitive limits at Apple.",
    'ai_infra':    "I am joining Amazon SDE II to work on cloud-side AI infrastructure.",
    'ai_infrastructure': "I am joining Amazon SDE II to work on cloud-side AI infrastructure.",
    'mlsys':       "I built ML systems in production at Apple (LLM serving, AWQ deployment, RAG on Java/Python).",
    'ml_system':   "I built ML systems in production at Apple (LLM serving, AWQ deployment, RAG on Java/Python).",
    'mlearning':   "I built ML systems in production at Apple.",
    'health':      "I built production systems at Apple; the health-ML applied side is interesting but less direct for my systems focus.",
    'biomedical':  "I built production systems at Apple; the biomedical side is interesting but less direct for my systems focus.",
    'drug':        "I built production systems at Apple; the drug-discovery side is interesting but less direct for my systems focus.",
    'chip':        "I built LLM serving stacks at Apple; the hardware underpinnings are the layer I want to learn.",
    'architecture': "I built LLM serving stacks at Apple; the architecture layer is what I want to learn.",
    'gpu':         "I built LLM serving stacks at Apple; the GPU side is the layer I want to learn.",
    'hardware':    "I built LLM serving stacks at Apple; the hardware underpinnings are what I want to learn.",
    'theory':      "I built production systems at Apple; the algorithmic/theory foundations are what I want to add.",
    'algorithm':   "I built production systems at Apple; the algorithmic foundations are what I want to add.",
    'streaming':   "I built streaming/distributed data systems at Apple.",
    'multimedia':  "I built production systems at Apple.",
    'hci':         "I built user-facing tools at Apple; the HCI side is interesting.",
    'human':       "I built user-facing tools at Apple.",
    'education':   "I built user-facing tools at Apple; the education-technology side is interesting.",
    'speech':      "I built speech and audio-adjacent systems at Apple (Siri infra).",
    'audio':       "I built speech and audio-adjacent systems at Apple (Siri infra).",
    'quantum':     "I built production systems at Apple; the quantum side is the frontier I want to learn.",
}

# Default Harsh experience for unmatched profs
DEFAULT_HARSH = "I built production systems at Apple on Java/Spring Boot and Python backends and deployed 4-bit quantized LLMs on edge devices."


def best_harsh_fit(text, used):
    """Pick the best Harsh experience for a prof based on research text. Avoid duplicates."""
    text_lower = text.lower()
    # Try multi-word keywords first (longer match wins)
    candidates = []
    for kw, bullet in HARSH_FIT.items():
        if kw in text_lower and bullet not in used:
            candidates.append((len(kw), bullet))
    candidates.sort(reverse=True)
    if candidates:
        return candidates[0][1]
    return DEFAULT_HARSH


def is_full_sentence_hook(h):
    """A 'real' hook has a verb, not just a citation fragment."""
    h = h.strip()
    if len(h) < 50:
        return False
    # Citations like "(KDD 2016, 30,000+ citations)" are not full sentences
    if h.startswith('(') and h.endswith(')'):
        return False
    if h.startswith('(') and h.endswith('citations)'):
        return False
    # Bold-label-only like "**GloVe (45,214 citations, EMNLP 2014)**" is not a sentence
    if h.startswith('**') and h.endswith('**') and len(h) < 100:
        return False
    # Look for any verb (including 3rd-person and past-tense forms)
    verbs = (
        r'\b(is|are|was|were|has|have|had|do|does|did|'
        r'build|builds|built|use|uses|used|'
        r'design|designs|designed|pioneer|pioneers|pioneered|'
        r'focus|focuses|focused|develop|develops|developed|'
        r'introduce|introduces|introduced|propose|proposes|proposed|'
        r'show|shows|showed|demonstrate|demonstrates|'
        r'lead|leads|led|founded|co-found|co-founded|'
        r'implement|implements|implemented|apply|applies|applied|'
        r'enable|enables|enabled|cover|covers|spans|span|'
        r'work|works|worked|direct|directs|directed|'
        r'create|creates|created|advance|advances|advanced|'
        r'combine|combines|combined|spans|cover|publish|publishes|'
        r'make|makes|made|take|takes|took|'
        r'form|forms|formed|represent|represents|'
        r'emphasize|emphasizes|recognized|known|aim|aims)\b'
    )
    if not re.search(verbs, h, re.IGNORECASE):
        return False
    return True


def clean_paper_label(text):
    """Strip the leading '- **...**' format from a §6/§7 item, keep the meaningful part."""
    # Remove leading markdown bold
    text = re.sub(r'^\*\*([^*]+)\*\*\s*[:\-—]?\s*', r'\1. ', text)
    # Remove parenthetical year info if it's the only content
    return text.strip()


def make_subj_from_research(s3, name):
    """Build a subject line from the research summary.

    Defensive against:
    - ALL CAPS names (e.g. "Ruslan SALAKHUTDINOV" — keep as Title Case)
    - Mid-sentence periods ("M.", "Ph.D", "U.S.A")
    - Mid-sentence bold ("the **current Stanford AI Lab Director**")
    """
    s3 = s3.strip()
    # Take first 250 chars (avoids mid-sentence period splits on M./Ph.D)
    first = s3[:250]
    # Find a good break point at a sentence end if possible
    m = re.search(r'^.*?[.!?]\s', first)
    if m and len(m.group(0)) > 80:
        first = m.group(0).strip()
    # Strip leading "X is a/an/the..." name+verb+article
    first = re.sub(
        r'^[A-Z][\w\.\-]+(?:\s+[A-Z][\w\.\-]+){0,3}\s+'
        r'(is|are|works?|focuses?|has|founded|pioneered|co-founded)\s+'
        r'(?:a|an|the|one of)\s*',
        '', first, count=1, flags=re.IGNORECASE
    )
    # Strip ALL **...** (leading AND mid-sentence), not just leading.
    # Also strip orphan ** (closing tag without opening, or vice versa) caused
    # by truncation cutting a bold pair in half.
    first = re.sub(r'\*\*([^*]+)\*\*', r'\1', first)
    first = first.replace('**', '')
    # Truncate
    first = first.strip().rstrip(',.')
    if not first:
        return f"SDE @ Apple/Amazon — interested in your work"
    if len(first) > 90:
        first = first[:87] + '...'
    return f"SDE @ Apple/Amazon — interested in {first}"


def normalize_name(name: str) -> str:
    """Convert ALL CAPS name to Title Case.

    "RUSLAN SALAKHUTDINOV" -> "Ruslan Salakhutdinov"
    "Lei Li" -> "Lei Li" (unchanged)
    "Tim Dettmers" -> "Tim Dettmers" (unchanged)

    Heuristic: if >= 80% of alpha chars are uppercase, treat as ALL CAPS and title-case.
    """
    if not name:
        return name
    alpha = [c for c in name if c.isalpha()]
    if not alpha:
        return name
    upper_count = sum(1 for c in alpha if c.isupper())
    if upper_count / len(alpha) < 0.8:
        return name
    # Title case
    return ' '.join(w.capitalize() for w in name.split())


# -----------------------------------------------------------
# Dossier parsing
# -----------------------------------------------------------
def read_md(path):
    with open(path) as f:
        return f.read()


def section(text, num):
    """Extract content under `## N. Title` until next `##` heading."""
    pattern = rf'^##\s*{num}\.\s*[^\n]*\n(.*?)(?=^##\s|\Z)'
    m = re.search(pattern, text, re.MULTILINE | re.DOTALL)
    return m.group(1).strip() if m else ''


def list_items(text):
    """Pull list items whether bulleted (-, *, +) or numbered (1. 2. 3.).

    If the line starts with a bold label followed by ':' or ' — ' (i.e. a true
    label separator), strip the label. Otherwise keep the bold inline as part
    of the sentence (e.g. "**GloVe** is the foundational ...").
    """
    items = []
    for line in text.splitlines():
        m = re.match(r'^\s*(?:[-*+]|\d+\.)\s+(.+?)\s*$', line)
        if not m:
            continue
        val = m.group(1).strip()
        # Only strip leading bold if it's followed by a label separator
        label_m = re.match(r'^\*\*([^*]+)\*\*\s*[:\-—]\s*(.+)$', val)
        if label_m:
            val = label_m.group(2).strip()
        # Strip dangling ** at end of bold mid-sentence
        val = re.sub(r'\*\*$', '', val)
        items.append(val)
    return [i for i in items if i]


def extract_cheat_sheet(s22):
    """Parse the markdown table in §22 to get best paper + research question."""
    out = {}
    m = re.search(r'\*\*Best Paper\*\*\s*\|?\s*([^\n|]+)', s22)
    if m:
        out['best_paper'] = m.group(1).strip()[:140]
    m = re.search(r'\*\*One Research Question\*\*\s*\|?\s*([^\n|]+)', s22)
    if m:
        out['one_q'] = m.group(1).strip()[:200]
    m = re.search(r'\*\*Email\*\*\s*\|?\s*([^\n|]+)', s22)
    if m:
        out['email'] = m.group(1).strip()
    m = re.search(r'\*\*Response Likelihood\*\*\s*\|?\s*([^\n|]+)', s22)
    if m:
        out['response'] = m.group(1).strip()
    m = re.search(r'\*\*Outreach Priority\*\*\s*\|?\s*#?(\d+)', s22)
    if m:
        out['rank'] = int(m.group(1))
    return out


def first_sentences(text, n=3):
    """First n sentences from a block of text."""
    sents = re.split(r'(?<=[.!?])\s+', text.strip())
    return ' '.join(sents[:n])


# -----------------------------------------------------------
# Per-prof builder
# -----------------------------------------------------------
def build_prof(prof_path, school):
    """Build a prof dict for the YAML from a dossier markdown file."""
    text = read_md(prof_path)
    name_match = re.search(r'^#\s*#?\d*\s*[—\-]?\s*(.+?)\s*[★\n]', text, re.MULTILINE)
    if not name_match:
        name_match = re.search(r'^#\s+(.+?)$', text, re.MULTILINE)
    full_name = name_match.group(1).strip().rstrip('*') if name_match else prof_path.stem
    # Normalize ALL CAPS names
    full_name = normalize_name(full_name)

    # Title: usually in the "**Title:**" line near top
    title_match = re.search(r'\*\*Title:\*\*\s*(.+)', text)
    title = title_match.group(1).strip() if title_match else "Professor"

    # Sections
    s2 = section(text, 2)
    s3 = section(text, 3)
    s6 = section(text, 6)
    s7 = section(text, 7)
    s11 = section(text, 11)
    s14 = section(text, 14)
    s16 = section(text, 16)
    s22 = section(text, 22)
    cheat = extract_cheat_sheet(s22)

    # Email: prefer §2, then cheat sheet
    email = ''
    m = re.search(r'\*\*Email:\*\*\s*[`*]?([\w\.\-\+]+@[\w\.\-]+)', s2)
    if m:
        email = m.group(1)
    elif cheat.get('email'):
        email = cheat['email']
    # Clean common patterns
    email = email.replace('(MIT email not yet publicly listed; previously ', '').replace(')', '')
    email = email.replace('(publicly listed on his CSAIL page)', '')
    email = email.replace('(publicly listed on her CSAIL page)', '')
    email = email.strip(' .,;:()')
    if 'not yet' in email.lower() or 'publicly' in email.lower() or not email:
        email = 'TBD'

    # Rank
    rank = cheat.get('rank', 99)
    # Tier
    likelihood = cheat.get('response', 'Medium')
    if 'Very High' in likelihood:
        tier = 1
    elif 'High' in likelihood:
        tier = 2
    else:
        tier = 3

    # Pull 3 hooks from §14
    raw_hooks = list_items(s14)
    # Prefer full-sentence hooks (§14 may have citation labels too)
    full_hooks = [h for h in raw_hooks if is_full_sentence_hook(h)]
    # Fall back to raw hooks (citation labels)
    if not full_hooks:
        full_hooks = [h for h in raw_hooks if len(h) > 30 and len(h) < 400]
    if not full_hooks:
        pubs = list_items(s6) + list_items(s7)
        pubs = [clean_paper_label(p) for p in pubs if len(p) > 30 and len(p) < 400]
        full_hooks = pubs

    # Take top n (3 for Tier 1-2, 2 for Tier 3)
    n_pairs = 3 if tier <= 2 else 2
    chosen_hooks = full_hooks[:n_pairs] if full_hooks else ["Their work in this area."]
    if len(chosen_hooks) < n_pairs:
        sop_first = first_sentences(s16, 1)
        while len(chosen_hooks) < n_pairs:
            chosen_hooks.append(sop_first if sop_first else "Their research in this area.")

    # Build fit_pairs — convert short citation labels to fuller sentences
    fit_pairs = []
    used = set()
    for h in chosen_hooks:
        # If it's just a citation label (no verb), wrap with context
        if not is_full_sentence_hook(h):
            # Use paper name + s3 first sentence
            paper_name = h.strip('*()')
            if len(paper_name) > 80:
                paper_name = paper_name[:77] + '...'
            tw = f"Their {paper_name} work, in the context of the research direction in this group."
        else:
            tw = h
            # Strip bold but keep rest of sentence
            tw = re.sub(r'\*\*([^*]+)\*\*', r'\1', tw)
            # Trim any leading "Your/Their" so the subject reads naturally
            tw = re.sub(r'^(Your|They|Their)\s+', '', tw, flags=re.IGNORECASE)
            # Capitalize first letter
            tw = tw[0].upper() + tw[1:] if tw else tw
        if len(tw) > 250:
            tw = tw[:247] + '...'
        my_fit = best_harsh_fit(h + ' ' + s3 + ' ' + s16, used)
        used.add(my_fit)
        fit_pairs.append({
            'their_work': tw,
            'my_fit': my_fit,
        })

    # Subject line: build from research summary
    subj = make_subj_from_research(s3, full_name)

    # Research question
    rq = cheat.get('one_q', '')
    if not rq:
        # Pull from §15 if no cheat sheet
        s15 = section(text, 15)
        qs = list_items(s15)
        if qs:
            rq = qs[0]

    # Notes
    notes = []
    if email == 'TBD':
        notes.append("Email not publicly listed — verify before sending")
    if tier == 1:
        notes.append(f"Tier 1 — {likelihood}; email this week")
    elif tier == 2:
        notes.append(f"Tier 2 — {likelihood}; email within 2 weeks")
    else:
        notes.append(f"Tier 3 — {likelihood}; email if time allows")

    return {
        'id': re.sub(r'[^a-z0-9_]', '_', full_name.lower()).strip('_'),
        'rank': rank,
        'tier': tier,
        'name': full_name,
        'title': title,
        'email': email,
        'response_likelihood': likelihood,
        'subject': subj,
        'fit_pairs': fit_pairs,
        'research_question': rq,
        'notes': notes,
    }


# -----------------------------------------------------------
# Common block (reused across all schools, identical to MIT)
# -----------------------------------------------------------
COMMON = {
    'from': {
        'name': 'Harsh Kashyap',
        'email': 'harsh.kashyap@gmail.com',
        'links': [
            'linkedin.com/in/harshkashyap',
            'github.com/harsh23kashyap',
            'harshkashyap.dev',
        ],
    },
    'salutation': "Dear Professor {last_name},",
    'signature': (
        "Best,\n"
        "Harsh Kashyap\n"
        "B.E. CSE, Thapar Institute (CGPA 9.71/10)\n"
        "Incoming SDE II, Amazon (Jul 2026) · ex-Apple SWE (Dec 2023 – Jul 2026)\n"
        "NYU research under Prof. Dennis Shasha · vector retrieval and semantic search\n"
        "harsh.kashyap@gmail.com  ·  linkedin.com/in/harshkashyap"
    ),
    'education': (
        "I graduated with a B.E. in Computer Science from Thapar Institute of "
        "Engineering & Technology in 2023 with a CGPA of 9.71/10, and did "
        "undergraduate research under Prof. Dennis Shasha at NYU on vector "
        "retrieval and semantic search."
    ),
    'experience': (
        "For the last two and a half years I have been a Software Engineer at "
        "Apple in Cupertino, where I built a RAG-style search system on "
        "Java/Spring Boot and Python backends and deployed 4-bit quantized LLMs "
        "on edge devices. I am joining Amazon as an SDE II in Austin in July "
        "2026, working on cloud-side AI infrastructure."
    ),
    'reason_for_ms': (
        "Two and a half years at Apple and an incoming Amazon SDE II role have "
        "given me strong production engineering in LLM and RAG systems, but I "
        "want the research methodology to push the field forward. I am "
        "targeting an MS (not a PhD) because I plan to return to industry, and "
        "I want 18-24 months of focused research training to make that next "
        "step."
    ),
    'goals': (
        "My goal is to build next-generation AI infrastructure: scalable "
        "retrieval, agentic RAG, and the serving stack that makes LLM "
        "applications production-grade. Your group's research agenda is the "
        "closest fit to where I want to take my career."
    ),
    'ask': (
        "I would value the chance to discuss three things: (a) whether you "
        "would be open to being named as a prospective advisor in my Statement "
        "of Purpose, (b) a 15-minute call in the next few weeks to discuss "
        "your group's current MS openings for 2026-27, and (c) any TA or RA "
        "availability in your group for the coming year."
    ),
    'pacing': {
        'send_window': 'weekday 09:00-11:00 local_time',
        'delay_between_emails_min': 180,
        'max_per_day': 8,
    },
}


# -----------------------------------------------------------
# YAML writer
# -----------------------------------------------------------
def yaml_str(s):
    """Quote a string for YAML output (use double quotes, escape internal)."""
    if s is None:
        return '""'
    # Use double-quoted form
    s = str(s).replace('\\', '\\\\').replace('"', '\\"').replace('\n', ' ')
    return f'"{s}"'


def write_school_yaml(school, profs):
    """Write outreach/professors/<school>.yaml."""
    # Sort by rank ascending; fall back to file order
    profs.sort(key=lambda p: p.get('rank', 99))

    lines = []
    lines.append(f'# {school}.yaml — Professor outreach for Harsh Kashyap')
    lines.append(f'# Program:  MS in EECS / corresponding dept, Fall 2026')
    lines.append(f'# Generated: 2026-07-25')
    lines.append(f'# Source:   00_Colleges/professor/{school}/01_*.md ... 20_*.md')
    lines.append(f'# Schema:   see outreach/SCHEMA.md (mirrors MIT.yaml)')
    lines.append('#')
    lines.append('# Each professor entry renders ONE personalised email using the')
    lines.append('# `common` block below.  Only the per-prof fields (subject,')
    lines.append('# fit_pairs, research_question, notes) vary.  Generated by')
    lines.append('# outreach/scripts/generate_yaml.py — review fit_pairs and tune')
    lines.append('# top-of-list profs before sending.')
    lines.append('')
    lines.append('school: ' + school)
    # Pull a school_full and department from the first prof's dossier
    school_full = school.replace('_', ' ')
    if school == 'MIT':
        school_full = 'Massachusetts Institute of Technology'
    elif school == 'CMU':
        school_full = 'Carnegie Mellon University'
    elif school == 'UC_Berkeley':
        school_full = 'University of California, Berkeley'
    elif school == 'UCLA':
        school_full = 'University of California, Los Angeles'
    elif school == 'UCSD':
        school_full = 'University of California, San Diego'
    elif school == 'UIUC':
        school_full = 'University of Illinois at Urbana-Champaign'
    elif school == 'UT_Austin':
        school_full = 'University of Texas at Austin'
    elif school == 'UWashington':
        school_full = 'University of Washington'
    elif school == 'UWaterloo':
        school_full = 'University of Waterloo'
    elif school == 'JHU':
        school_full = 'Johns Hopkins University'
    elif school == 'UPenn':
        school_full = 'University of Pennsylvania'
    elif school == 'UBC':
        school_full = 'University of British Columbia'
    elif school == 'UMD':
        school_full = 'University of Maryland'
    elif school == 'USC':
        school_full = 'University of Southern California'
    elif school == 'Georgia_Tech':
        school_full = 'Georgia Institute of Technology'
    elif school == 'UChicago':
        school_full = 'University of Chicago'
    lines.append(f'school_full: {school_full}')
    lines.append('program: "MS (Fall 2026)"')
    lines.append('generated_at: 2026-07-25')
    lines.append('')
    lines.append('common:')
    lines.append('  from:')
    lines.append(f'    name: {COMMON["from"]["name"]}')
    lines.append(f'    email: {COMMON["from"]["email"]}')
    lines.append('    links:')
    for link in COMMON['from']['links']:
        lines.append(f'      - {link}')
    lines.append('')
    lines.append(f'  salutation: "{COMMON["salutation"]}"')
    lines.append('')
    lines.append('  signature: |')
    for sl in COMMON['signature'].split('\n'):
        lines.append(f'    {sl}')
    lines.append('')
    lines.append('  education: |')
    for sl in COMMON['education'].split('\n'):
        lines.append(f'    {sl}')
    lines.append('')
    lines.append('  experience: |')
    for sl in COMMON['experience'].split('\n'):
        lines.append(f'    {sl}')
    lines.append('')
    lines.append('  reason_for_ms: |')
    for sl in COMMON['reason_for_ms'].split('\n'):
        lines.append(f'    {sl}')
    lines.append('')
    lines.append('  goals: |')
    for sl in COMMON['goals'].split('\n'):
        lines.append(f'    {sl}')
    lines.append('')
    lines.append('  ask: |')
    for sl in COMMON['ask'].split('\n'):
        lines.append(f'    {sl}')
    lines.append('')
    lines.append('  pacing:')
    lines.append(f'    send_window: "{COMMON["pacing"]["send_window"]}"')
    lines.append(f'    delay_between_emails_min: {COMMON["pacing"]["delay_between_emails_min"]}')
    lines.append(f'    max_per_day: {COMMON["pacing"]["max_per_day"]}')
    lines.append('')
    lines.append('professors:')
    lines.append('')

    for p in profs:
        lines.append(f"  - id: {p['id']}")
        lines.append(f"    rank: {p['rank']}")
        lines.append(f"    tier: {p['tier']}")
        lines.append(f"    name: {yaml_str(p['name'])}")
        lines.append(f"    title: {yaml_str(p['title'])}")
        lines.append(f"    email: {p['email']}")
        lines.append(f"    response_likelihood: {yaml_str(p['response_likelihood'])}")
        lines.append('')
        lines.append(f"    subject: {yaml_str(p['subject'])}")
        lines.append('')
        lines.append('    fit_pairs:')
        for pair in p['fit_pairs']:
            lines.append(f"      - their_work: {yaml_str(pair['their_work'])}")
            lines.append(f"        my_fit: {yaml_str(pair['my_fit'])}")
        lines.append('')
        lines.append(f"    research_question: {yaml_str(p['research_question'])}")
        lines.append('')
        lines.append('    notes:')
        for n in p['notes']:
            lines.append(f"      - {yaml_str(n)}")
        lines.append('')

    # Send summary
    n_t1 = sum(1 for p in profs if p['tier'] == 1)
    n_t2 = sum(1 for p in profs if p['tier'] == 2)
    n_t3 = sum(1 for p in profs if p['tier'] == 3)
    n_tbd = sum(1 for p in profs if p['email'] == 'TBD')
    lines.append('send_summary:')
    lines.append(f'  total_profs: {len(profs)}')
    lines.append(f'  tier_1: {n_t1}')
    lines.append(f'  tier_2: {n_t2}')
    lines.append(f'  tier_3: {n_t3}')
    lines.append(f'  emails_missing: {n_tbd}')
    lines.append('')

    out_path = OUT_DIR / f'{school}.yaml'
    with open(out_path, 'w') as f:
        f.write('\n'.join(lines))
    return out_path


# -----------------------------------------------------------
# Main
# -----------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--school', help='Generate only for this school (default: all)')
    ap.add_argument('--force', action='store_true', help='Overwrite existing YAMLs')
    ap.add_argument('--no-skip-hand-tuned', action='store_true',
                    help='Also overwrite HAND-TUNED entries (default: skip them)')
    args = ap.parse_args()

    schools = sorted([d.name for d in DOSSIER_DIR.iterdir() if d.is_dir()])
    if args.school:
        schools = [args.school]

    for school in schools:
        out_path = OUT_DIR / f'{school}.yaml'
        if out_path.exists() and not args.force:
            print(f"  [skip] {school} (already exists, use --force to overwrite)")
            continue

        dossier = DOSSIER_DIR / school
        prof_files = sorted([f for f in dossier.glob('*.md') if f.name != 'INDEX.md'])
        if not prof_files:
            print(f"  [skip] {school} (no prof files)")
            continue

        profs = []
        for pf in prof_files:
            try:
                p = build_prof(pf, school)
                profs.append(p)
            except Exception as e:
                print(f"  [warn] {pf.name}: {e}")

        # Preserve HAND-TUNED entries from the existing YAML
        if not args.no_skip_hand_tuned and out_path.exists():
            try:
                with open(out_path) as fp:
                    existing = yaml.safe_load(fp)
                if existing and 'professors' in existing:
                    hand_tuned_by_id = {
                        p['id']: p for p in existing['professors']
                        if any('HAND-TUNED' in n for n in p.get('notes', []))
                    }
                    if hand_tuned_by_id:
                        kept = 0
                        for new_p in profs:
                            if new_p['id'] in hand_tuned_by_id:
                                # Preserve the hand-tuned entry as-is
                                idx = profs.index(new_p)
                                profs[idx] = hand_tuned_by_id[new_p['id']]
                                kept += 1
                        if kept:
                            print(f"  [preserve] {school}: {kept} hand-tuned entries kept")
            except Exception as e:
                print(f"  [warn] could not preserve hand-tuned for {school}: {e}")

        out = write_school_yaml(school, profs)
        n_tbd = sum(1 for p in profs if p['email'] == 'TBD')
        n_hand = sum(1 for p in profs if any('HAND-TUNED' in n for n in p.get('notes', [])))
        print(f"  [ok] {school}: {len(profs)} profs, {n_tbd} emails missing, {n_hand} hand-tuned -> {out.name}")


if __name__ == '__main__':
    main()
