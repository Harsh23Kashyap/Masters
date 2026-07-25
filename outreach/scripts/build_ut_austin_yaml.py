#!/usr/bin/env python3.11
"""
build_ut_austin_yaml.py — parse the hand-crafted UT_AUSTIN_OUTREACH.md
into the v2 outreach/professors/UT_Austin.yaml.

The v2 schema differs from the auto-generated one in three ways:

  1. Body is 90% identical (shared via `common`), only the research-area
     paragraph and paper/connection lines change per prof.
  2. The 3 alignment bullets are shared by template in
     `common.bullets_by_template` and overridden per prof if needed.
  3. Body preserves **bold** and *italic* markdown markers so Gmail can
     render them in the compose box.

Usage:
    python3.11 build_ut_austin_yaml.py [--out PATH] [--src PATH]
"""
import re
import sys
import yaml
import argparse
from pathlib import Path

ROOT = Path('/Users/harshkashyap/Projects/Personal/Documents/Masters')
DEFAULT_SRC = ROOT / '00_Colleges' / 'professor' / 'UT_Austin' / 'UT_AUSTIN_OUTREACH.md'
DEFAULT_OUT = ROOT / 'outreach' / 'professors' / 'UT_Austin.yaml'

# -----------------------------------------------------------
# 8 alignment templates
# -----------------------------------------------------------
TEMPLATE_MAP = {
    1: 'genai_llms',
    2: 'systems_distributed',
    3: 'databases',
    4: 'networking',
    5: 'ml_systems',
    6: 'se_pl',
    7: 'computer_vision',
    8: 'security',
}
TEMPLATE_NAME = {v: f"{k}. {n}" for k, v in TEMPLATE_MAP.items() for n in [
    'Generative AI / LLMs / Agents / RAG' if v == 'genai_llms' else
    'Systems / Distributed Systems' if v == 'systems_distributed' else
    'Databases / Data Systems' if v == 'databases' else
    'Networking' if v == 'networking' else
    'Machine Learning Systems' if v == 'ml_systems' else
    'SE/PL' if v == 'se_pl' else
    'Computer Vision' if v == 'computer_vision' else
    'Security'
]}

# -----------------------------------------------------------
# Common block (shared across all 20 profs)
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
        "**Harsh Kashyap**\n"
        "Software Development Engineer II, Amazon\n"
        "**Email:** harsh.kashyap2001@gmail.com\n"
        "**LinkedIn:** https://linkedin.com/in/harsh-kashyap\n"
        "**GitHub:** https://github.com/Harsh23Kashyap\n"
        "**Resume:** https://drive.google.com/file/d/1AfuFxxgtOrAm24jCmc8R3HjMmOsBcRip/view?usp=sharing"
    ),
    'hope_line': "I hope you are doing well.",
    'background': (
        "My name is Harsh Kashyap, and I am currently a **Software Development "
        "Engineer II at Amazon**. Before joining Amazon, I spent **nearly three "
        "years at Apple** building **AI-powered developer tools** and "
        "**large-scale cellular systems**. I graduated from **Thapar Institute "
        "of Engineering and Technology** with a **CGPA of 9.71/10**, and I plan "
        "to apply for the **MS in Computer Science** program for **Fall 2027**."
    ),
    'closing': (
        "Given the overlap between your group's research and my background, I was "
        "wondering whether you expect to supervise Master's students for Fall 2027. "
        "If so, I would greatly appreciate the opportunity to discuss whether my "
        "background could be a good fit for your lab."
    ),
    'resume_prompt': (
        "I have attached my resume for your reference. If the attachment does not "
        "come through, you may also view it here:\n\n"
        "**Resume:** https://drive.google.com/file/d/1AfuFxxgtOrAm24jCmc8R3HjMmOsBcRip/view?usp=sharing"
    ),
    'thank_you': "Thank you very much for your time and consideration. I look forward to hearing from you.",
    'sign_off': "Best regards,",
    'bullets_by_template': {
        'ml_systems': [
            "Research lies at the intersection of **machine learning** and **systems**",
            "Built retrieval systems, optimized large-scale data processing, and deployed **AI-powered platforms** across projects at *NYU*, *Apple*, and the *University of Edinburgh*",
            "These experiences strengthened my interest in **efficient ML infrastructure**, **scalable training and inference systems**, and **production AI platforms**",
        ],
        'computer_vision': [
            "Broader interests include **machine learning** and **computer vision**",
            "Academic and industrial experience has given me a strong foundation in **deploying ML systems at scale**",
            "Excited by opportunities to apply these techniques to **visual understanding** and **multimodal learning**",
        ],
        'genai_llms': [
            "Built a configurable framework for deploying **domain-specific RAG assistants** at *NYU*",
            "Developed **LLM-powered debugging** and **knowledge-retrieval systems** for large engineering teams at *Apple*",
            "Contributed to open-source LLM platforms including *Dify* and *RAGFlow*, strengthening my interest in **scalable AI systems** and **model infrastructure**",
        ],
        'networking': [
            "At *Apple*, worked on **LTE and 5G protocol development**, **cellular testing infrastructure**, and **telecom knowledge systems**",
            "Contributed to **Named Data Networking (NDN)** research at *UCLA*: implemented **certificate revocation** and **trust-validation mechanisms**",
            "These projects inspired my interest in **future network architectures** and **reliable distributed communication systems**",
        ],
        'systems_distributed': [
            "**Cost-aware query optimization** for *Apache DataFusion* at the *University of Edinburgh*",
            "Built **large-scale engineering infrastructure** and **automation platforms** used across hundreds of engineers at *Apple*",
            "These experiences motivated my interest in **distributed systems**, **storage**, and **performance optimization**",
        ],
        'databases': [
            "Developed an **explainable runtime cost model** for *Apache DataFusion* at the *University of Edinburgh*",
            "Other projects involved **vector databases**, **retrieval systems**, and **large-scale information retrieval pipelines**",
            "These experiences sparked my interest in **modern database** and **data-management systems**",
        ],
        'se_pl': [
            "Built **production backends** on Java/Spring Boot and C++",
            "Worked on **compiler-adjacent tools** and **program analysis** at *Apple*",
            "These experiences motivated my interest in **PL design** and **formal methods**",
        ],
        'security': [
            "Built systems at *Apple* where **privacy** is a core value",
            "Worked on **cellular** and **network security** at *Apple*",
            "These experiences motivated my interest in **applied security** and **cryptography**",
        ],
    },
    'pacing': {
        'send_window': 'Tue–Thu morning US Central (9-11 AM)',
        'delay_between_emails_min': 180,
        'max_per_day': 8,
    },
}


# -----------------------------------------------------------
# Parser
# -----------------------------------------------------------
def split_prof_blocks(text: str) -> list[tuple[int, str, str]]:
    """Return [(rank, name, block), ...]."""
    blocks = re.split(r'\n####\s*Professor\s*#(\d+)\s*[—\-]\s*(.+?)\n', text)
    out = []
    # blocks structure: [preamble, g1_rank, g2_name, body1, g1_rank, g2_name, body2, ...]
    for i in range(1, len(blocks), 3):
        rank = int(blocks[i])
        name = blocks[i + 1].strip()
        body = blocks[i + 2]
        out.append((rank, name, body))
    return out


def extract_field(body: str, label: str) -> str:
    """Extract a `- **Label:** value` field from a prof block."""
    m = re.search(rf'-\s*\*\*{re.escape(label)}:\*\*\s*(.+)', body)
    return m.group(1).strip() if m else ''


def extract_subject(body: str) -> str:
    """Extract the subject line and rewrite to a shorter, natural form.

    The source doc has long, formulaic subjects like
        Prospective Fall 2027 MS Applicant – ML Theory + Hardness of Learning
        + Kernel Methods (UT Austin CS)
    We strip the "Prospective ... Applicant – " prefix and the " (UT Austin CS)"
    suffix, then reformat as "[research area] — research inquiry" which is
    4-7 words and reads more naturally.
    """
    m = re.search(r'\*\*Subject:\*\*\s*\*([^\n]+)\*', body)
    if not m:
        return ''
    raw = m.group(1).strip()
    # Strip the "Prospective Fall 2027 MS Applicant – " prefix
    raw = re.sub(r'^Prospective\s+Fall\s+\d+\s+MS\s+Applicant\s+[—\-–]\s*', '', raw, flags=re.IGNORECASE)
    # Strip the " (UT Austin CS)" or "(UT Austin)" suffix
    raw = re.sub(r'\s*\((UT Austin[^)]*)\)\s*$', '', raw, flags=re.IGNORECASE)
    raw = raw.strip()
    if not raw:
        return ''
    return f"{raw} — research inquiry"


def extract_intro_and_bullets(body: str) -> tuple[str, list[str]]:
    """From `**Email Body**` block, extract the per-prof intro paragraph
    and the 3 alignment bullets. The Harsh background paragraph is skipped
    (it's already in the common block)."""
    m = re.search(r'\*\*Email Body\*\*\s*\n\n(.*?)\n\nGiven the overlap', body, re.DOTALL)
    if not m:
        return '', []
    email_body = m.group(1)
    # Find the Harsh background paragraph (starts with "My name is Harsh Kashyap")
    bg_match = re.search(
        r'My name is Harsh Kashyap.*?MS in Computer Science program for Fall 2027\.',
        email_body, re.DOTALL
    )
    if not bg_match:
        return '', []
    # Per-prof intro: everything after the Harsh background
    after_bg = email_body[bg_match.end():].strip()
    # Split into intro paragraph and bullets
    lines = after_bg.split('\n')
    intro_lines = []
    bullets = []
    in_bullets = False
    for line in lines:
        s = line.strip()
        if s.startswith('- '):
            in_bullets = True
            bullets.append(s[2:].strip())
        elif not s:
            if not in_bullets and intro_lines:
                # blank line within intro — keep going
                continue
            elif in_bullets:
                continue
        else:
            if not in_bullets:
                intro_lines.append(s)
    intro = ' '.join(intro_lines).strip()
    # Clean up: collapse multiple spaces from " ".join
    intro = re.sub(r'\s+', ' ', intro)
    return intro, bullets


def extract_priority_and_hook(body: str) -> tuple[int, str, str, str]:
    """From **Notes** block, extract priority rank, key hook, send window, summary."""
    m_notes = re.search(r'\*\*Notes\*\*\s*\n\n(.*?)(?=\n---|\n##|\Z)', body, re.DOTALL)
    if not m_notes:
        return 99, '', '', ''
    notes = m_notes.group(1)
    # Priority
    pm = re.search(r'-\s*\*\*Priority:\*\*\s*#(\d+)\s*[—\-]\s*([^.\n]+)', notes)
    priority_rank = int(pm.group(1)) if pm else 99
    priority_summary = pm.group(2).strip() if pm else ''
    # Key hook
    hm = re.search(r'-\s*\*\*Key hook:\*\*\s*(.+)', notes)
    key_hook = hm.group(1).strip() if hm else ''
    # Send window
    wm = re.search(r'-\s*\*\*Send window:\*\*\s*(.+)', notes)
    send_window = wm.group(1).strip() if wm else ''
    return priority_rank, priority_summary, key_hook, send_window


def make_id(name: str) -> str:
    """Normalize prof name to id (matches MIT.yaml convention)."""
    s = re.sub(r'[^a-z0-9]+', '_', name.lower())
    s = re.sub(r'_+', '_', s).strip('_')
    return s


def tier_from_priority(rank: int) -> int:
    """1-4 = Tier 1; 5-10 = Tier 2; 11+ = Tier 3."""
    if rank <= 4:
        return 1
    if rank <= 10:
        return 2
    return 3


def parse_doc(text: str) -> list[dict]:
    profs = []
    for rank, name, body in split_prof_blocks(text):
        email = extract_field(body, 'Email')
        title = extract_field(body, 'Title')
        research_areas = extract_field(body, 'Research Areas')
        # Alignment Template: "5. Machine Learning Systems"
        at = extract_field(body, 'Alignment Template')
        at_match = re.match(r'(\d+)\.\s*(.+)', at)
        template_num = int(at_match.group(1)) if at_match else 0
        alignment_template = TEMPLATE_MAP.get(template_num, 'ml_systems')
        subject = extract_subject(body)
        intro, _ = extract_intro_and_bullets(body)
        # priority_rank, priority_summary, key_hook, send_window
        _, prio_summary, key_hook, send_window = extract_priority_and_hook(body)
        # Tier: rank from heading is the source of truth
        tier = tier_from_priority(rank)
        # Title cleanup: strip "**...**" for cleaner rendering
        title_clean = re.sub(r'\*\*([^*]+)\*\*', r'\1', title)
        title_clean = re.sub(r'\s+', ' ', title_clean).strip().rstrip(';').strip()
        # Use 1 question for research_question (from the doc's notes context)
        # Most notes don't have a question, so derive from key_hook
        rq = f"What is the most leveraged research direction from your {research_areas.split(',')[0].strip()} work for the next 18-24 months?"
        profs.append({
            'id': make_id(name),
            'rank': rank,
            'tier': tier,
            'name': name,
            'title': title_clean,
            'email': email,
            'response_likelihood': 'Very High' if tier == 1 else 'High' if tier == 2 else 'Medium',
            'research_areas': research_areas,
            'alignment_template': alignment_template,
            'alignment_template_full': at,
            'subject': subject,
            'intro': intro,
            'research_question': rq,
            'notes': [
                f"HAND-TUNED v2 — full body (alignment template: {alignment_template})",
                f"Priority: #{rank} — {prio_summary}" if prio_summary else f"Priority: #{rank}",
                f"Key hook: {key_hook}" if key_hook else "",
                f"Send window: {send_window}" if send_window else "",
            ],
        })
    return profs


# -----------------------------------------------------------
# YAML writer
# -----------------------------------------------------------
def write_yaml(out_path: Path, profs: list[dict]) -> None:
    """Write a hand-readable v2 YAML."""
    profs.sort(key=lambda p: p['rank'])
    L = []
    L.append("# UT_Austin.yaml — Professor outreach for Harsh Kashyap")
    L.append("# Program:  MS in Computer Science, Fall 2027")
    L.append("# Schema:   v2 — per-prof customisation with **bold** + *italic* + bullets")
    L.append("# Source:   00_Colleges/professor/UT_Austin/UT_AUSTIN_OUTREACH.md (hand-crafted)")
    L.append("# Renderer: cli/email/send_professor.py — v2 path (intro + bullets + closing)")
    L.append("#")
    L.append("# Each prof entry has:")
    L.append("#   subject  — full subject line (often wrapped in *...* for emphasis)")
    L.append("#   intro    — per-prof research paragraph (1 paper + 1 contribution + 1 thing liked)")
    L.append("#   alignment_template — one of 8 templates; picks bullets from common.bullets_by_template")
    L.append("#   notes    — internal hints (not in email body)")
    L.append("#")
    L.append("# The 90%-shared body (greeting, hope_line, background, closing, resume_prompt,")
    L.append("# thank_you, sign_off, signature) lives in `common` below. Only the research")
    L.append("# paragraph and the 3 alignment bullets vary per prof.")
    L.append("")
    L.append("school: UT_Austin")
    L.append("school_full: University of Texas at Austin")
    L.append('program: "MS (Fall 2027)"')
    L.append("generated_at: 2026-07-25")
    L.append("schema_version: 2")
    L.append("")
    L.append("common:")
    L.append("  from:")
    L.append(f"    name: {COMMON['from']['name']}")
    L.append(f"    email: {COMMON['from']['email']}")
    L.append("    links:")
    for link in COMMON['from']['links']:
        L.append(f"      - {link}")
    L.append("")
    L.append(f'  salutation: "{COMMON["salutation"]}"')
    L.append("")
    L.append("  # 6-line signature block (literal block scalar)")
    L.append("  signature: |")
    for sl in COMMON['signature'].split('\n'):
        L.append(f"    {sl}")
    L.append("")
    L.append("  # === v2 sections (shared by all 20 profs) ===")
    L.append("  hope_line: |")
    L.append(f"    {COMMON['hope_line']}")
    L.append("")
    L.append("  background: |")
    for sl in COMMON['background'].split('\n'):
        L.append(f"    {sl}")
    L.append("")
    L.append("  closing: |")
    for sl in COMMON['closing'].split('\n'):
        L.append(f"    {sl}")
    L.append("")
    L.append("  resume_prompt: |")
    for sl in COMMON['resume_prompt'].split('\n'):
        L.append(f"    {sl}")
    L.append("")
    L.append("  thank_you: |")
    L.append(f"    {COMMON['thank_you']}")
    L.append("")
    L.append("  sign_off: |")
    L.append(f"    {COMMON['sign_off']}")
    L.append("")
    L.append("  # 8 alignment-template bullet sets — shared by all profs at that template")
    L.append("  bullets_by_template:")
    for tpl_key in ['ml_systems', 'computer_vision', 'genai_llms', 'networking',
                    'systems_distributed', 'databases', 'se_pl', 'security']:
        L.append(f"    {tpl_key}:")
        for b in COMMON['bullets_by_template'][tpl_key]:
            L.append(f"      - \"{b}\"")
    L.append("")
    L.append("  pacing:")
    L.append(f"    send_window: \"{COMMON['pacing']['send_window']}\"")
    L.append(f"    delay_between_emails_min: {COMMON['pacing']['delay_between_emails_min']}")
    L.append(f"    max_per_day: {COMMON['pacing']['max_per_day']}")
    L.append("")
    L.append("professors:")
    L.append("")

    for p in profs:
        L.append(f"  - id: {p['id']}")
        L.append(f"    rank: {p['rank']}")
        L.append(f"    tier: {p['tier']}")
        # Use double-quoted strings with escaping
        L.append(f"    name: \"{p['name'].replace(chr(34), chr(92)+chr(34))}\"")
        L.append(f"    title: \"{p['title'].replace(chr(34), chr(92)+chr(34))}\"")
        L.append(f"    email: {p['email']}")
        L.append(f"    response_likelihood: \"{p['response_likelihood']}\"")
        L.append(f"    alignment_template: {p['alignment_template']}")
        L.append("")
        L.append(f"    subject: \"{p['subject'].replace(chr(34), chr(92)+chr(34))}\"")
        L.append("")
        L.append("    intro: |")
        for sl in p['intro'].split('\n'):
            L.append(f"      {sl}" if sl.strip() else "")
        L.append("")
        L.append(f"    research_question: \"{p['research_question'].replace(chr(34), chr(92)+chr(34))}\"")
        L.append("")
        L.append("    notes:")
        for n in p['notes']:
            if n:
                L.append(f"      - \"{n.replace(chr(34), chr(92)+chr(34))}\"")
        L.append("")

    # Summary
    n_t1 = sum(1 for p in profs if p['tier'] == 1)
    n_t2 = sum(1 for p in profs if p['tier'] == 2)
    n_t3 = sum(1 for p in profs if p['tier'] == 3)
    L.append("send_summary:")
    L.append(f"  total_profs: {len(profs)}")
    L.append(f"  tier_1: {n_t1}")
    L.append(f"  tier_2: {n_t2}")
    L.append(f"  tier_3: {n_t3}")
    L.append(f"  emails_missing: 0")
    L.append("  alignment_distribution:")
    from collections import Counter
    cnt = Counter(p['alignment_template'] for p in profs)
    for tpl, n in sorted(cnt.items(), key=lambda x: -x[1]):
        L.append(f"    {tpl}: {n}")
    L.append("")

    out_path.write_text('\n'.join(L))
    print(f"  [ok] wrote {out_path} — {len(profs)} profs")


# -----------------------------------------------------------
# Main
# -----------------------------------------------------------
def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', type=Path, default=DEFAULT_SRC, help='Path to UT_AUSTIN_OUTREACH.md')
    ap.add_argument('--out', type=Path, default=DEFAULT_OUT, help='Path to UT_Austin.yaml')
    args = ap.parse_args()

    if not args.src.exists():
        sys.exit(f"Source not found: {args.src}")
    text = args.src.read_text(encoding='utf-8')
    profs = parse_doc(text)
    write_yaml(args.out, profs)


if __name__ == '__main__':
    main()
