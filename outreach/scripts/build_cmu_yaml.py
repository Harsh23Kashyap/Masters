#!/usr/bin/env python3.11
"""
build_cmu_yaml.py — parse the hand-crafted CMU_OUTREACH.md
into the v2 outreach/professors/CMU.yaml.

The v2 schema is the per-prof customised layout where 90% of the email
body is shared via `common` and only the research-area paragraph + paper
line + per-prof bullets change per prof. v2 also preserves **bold** and
*italic* markdown markers so the formatted-typing path can apply real
formatting via Cmd+B / Cmd+I / Cmd+U in Gmail.

CMU doc has 58 profs (the v2 layout is the same as UT Austin). The
per-prof `bullets` are read directly from the doc (4 bullets in some
profs, 3 in others — they're hand-written, not template-aligned).

Usage:
    python3.11 build_cmu_yaml.py [--out PATH] [--src PATH]
"""
import re
import sys
import yaml
import argparse
from pathlib import Path
from collections import Counter

ROOT = Path('/Users/harshkashyap/Projects/Personal/Documents/Masters')
DEFAULT_SRC = ROOT / '00_Colleges' / 'professor' / 'CMU' / 'CMU_OUTREACH.md'
DEFAULT_OUT = ROOT / 'outreach' / 'professors' / 'CMU.yaml'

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

# -----------------------------------------------------------
# Common block (shared across all 58 profs)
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
        "**Resume:** https://drive.google.com/file/d/1vMfRXf3S1X7aou2Yra_av6t98NT7Tn5T/view?usp=sharing"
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
        "**Resume:** https://drive.google.com/file/d/1vMfRXf3S1X7aou2Yra_av6t98NT7Tn5T/view?usp=sharing"
    ),
    'thank_you': "Thank you very much for your time and consideration. I look forward to hearing from you.",
    'sign_off': "Best regards,",
    'pacing': {
        'send_window': 'Tue–Thu morning US Eastern (9-11 AM)',
        'delay_between_emails_min': 180,
        'max_per_day': 8,
    },
}


# -----------------------------------------------------------
# Parser
# -----------------------------------------------------------
def split_prof_blocks(text: str) -> list[tuple[int, str, str]]:
    """Return [(rank, name, body), ...]."""
    blocks = re.split(r'\n####\s*Professor\s*#(\d+)\s*[—\-]\s*(.+?)\n', text)
    out = []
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

    The CMU doc has long, formulaic subjects like
        Prospective Fall 2027 MS Applicant – LLM Information Retrieval + Dense
        Retrieval + FLAME (CMU LTI)
    We strip the prefix and the (CMU XXX) suffix, then reformat as
    "[research area] — research inquiry".
    """
    m = re.search(r'\*\*Subject:\*\*\s*\*([^\n]+)\*', body)
    if not m:
        return ''
    raw = m.group(1).strip()
    raw = re.sub(r'^Prospective\s+Fall\s+\d+\s+MS\s+Applicant\s+[—\-–]\s*', '', raw, flags=re.IGNORECASE)
    raw = re.sub(r'\s*\(CMU[^)]*\)\s*$', '', raw, flags=re.IGNORECASE)
    raw = raw.strip()
    if not raw:
        return ''
    return f"{raw} — research inquiry"


def extract_intro_and_bullets(body: str) -> tuple[str, list[str]]:
    """From `**Email Body**` block, extract the per-prof intro paragraph
    and the alignment bullets. The Harsh background paragraph is skipped
    (it's already in the common block)."""
    m = re.search(r'\*\*Email Body\*\*\s*\n\n(.*?)\n\nGiven the overlap', body, re.DOTALL)
    if not m:
        return '', []
    email_body = m.group(1)
    # Find the Harsh background paragraph (starts with "My name is Harsh Kashyap").
    # Allow optional **bold** markers around "MS in Computer Science" and "Fall 2027".
    bg_match = re.search(
        r'My name is Harsh Kashyap.*?\*?\*MS in Computer Science\*?\* program for \*?\*Fall 2027\*?\*\.',
        email_body, re.DOTALL
    )
    if not bg_match:
        return '', []
    # Per-prof intro: everything after the Harsh background
    after_bg = email_body[bg_match.end():].strip()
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
                continue
            elif in_bullets:
                continue
        else:
            if not in_bullets:
                intro_lines.append(s)
    intro = ' '.join(intro_lines).strip()
    intro = re.sub(r'\s+', ' ', intro)
    return intro, bullets


def extract_priority_and_hook(body: str) -> tuple[int, str, str, str]:
    """From **Notes** block, extract priority rank, key hook, send window, summary."""
    m_notes = re.search(r'\*\*Notes\*\*\s*\n+(.*?)(?=\n---|\n##|\Z)', body, re.DOTALL)
    if not m_notes:
        return 99, '', '', ''
    notes = m_notes.group(1)
    pm = re.search(r'-\s*\*\*Priority:\*\*\s*(.+)', notes)
    priority_summary = pm.group(1).strip() if pm else ''
    hm = re.search(r'-\s*\*\*Key hook:\*\*\s*(.+)', notes)
    key_hook = hm.group(1).strip() if hm else ''
    wm = re.search(r'-\s*\*\*Send window:\*\*\s*(.+)', notes)
    send_window = wm.group(1).strip() if wm else ''
    return 99, priority_summary, key_hook, send_window


def make_id(name: str) -> str:
    s = re.sub(r'[^a-z0-9]+', '_', name.lower())
    s = re.sub(r'_+', '_', s).strip('_')
    return s


def normalize_name(name: str) -> str:
    """Convert ALL CAPS name to Title Case. Also handle doubled names like
    'Lei LiLEI LI' (CMU dossier quirk: first occurrence is correct, second
    is a duplicate in all caps).

    'RUSLAN SALAKHUTDINOV' -> 'Ruslan Salakhutdinov'
    'Lei Li' -> 'Lei Li' (unchanged)
    'Lei LiLEI LI' -> 'Lei Li'
    'Pradeep RavikumarPRADEEP RAVIKUMAR' -> 'Pradeep Ravikumar'
    """
    if not name:
        return name
    # Handle doubled names: if the second half is the all-caps duplicate
    # of the first half, drop the duplicate.
    n = len(name)
    for split_at in range(1, n):
        first = name[:split_at]
        second = name[split_at:]
        if first and second and first.lower() == second.lower():
            return ' '.join(w.capitalize() for w in first.split())
    # Otherwise, if name is mostly upper-case, title-case it.
    alpha = [c for c in name if c.isalpha()]
    if not alpha:
        return name
    upper_count = sum(1 for c in alpha if c.isupper())
    if upper_count / len(alpha) < 0.8:
        return name
    return ' '.join(w.capitalize() for w in name.split())


# Hardcoded fallback emails for profs whose dossier files don't list one.
# (CMU dossier quirk for a couple of LTI faculty + the 2 SKIP'd Emeritus/
# Consulting profs we explicitly marked SKIP but still want emails for.)
FALLBACK_EMAILS = {
    3: 'gneubig@cs.cmu.edu',     # Graham Neubig
    10: 'mgormley@cs.cmu.edu',    # Matt Gormley
    21: 'mblum@cs.cmu.edu',       # Manuel Blum (University Professor Emeritus — SKIP)
    25: 'garth@cmu.edu',          # Garth A. Gibson (Consulting Prof — SKIP)
}


def parse_doc(text: str) -> list[dict]:
    profs = []
    for rank, name, body in split_prof_blocks(text):
        # Normalize ALL CAPS names
        name = normalize_name(name.strip())
        raw_email = extract_field(body, 'Email').strip()
        # Detect explicit SKIP in notes (e.g. "**SKIP** — Emeritus / Consulting Prof")
        # Use \n+ to accept either \n (single) or \n\n (double) after **Notes** —
        # the CMU doc has single-newline, UT Austin has double-newline.
        notes_block = re.search(r'\*\*Notes\*\*\s*\n+(.*?)(?=\n---|\n##|\Z)', body, re.DOTALL)
        is_skipped = bool(notes_block and re.search(r'\*\*SKIP\*\*', notes_block.group(1)))

        title = extract_field(body, 'Title')
        research_areas = extract_field(body, 'Research Areas')
        at = extract_field(body, 'Alignment Template')
        at_match = re.match(r'(\d+)\.\s*(.+)', at)
        template_num = int(at_match.group(1)) if at_match else 0
        alignment_template = TEMPLATE_MAP.get(template_num, 'ml_systems')
        subject = extract_subject(body)
        intro, bullets = extract_intro_and_bullets(body)
        _, prio_summary, key_hook, send_window = extract_priority_and_hook(body)
        # Title cleanup
        title_clean = re.sub(r'\*\*([^*]+)\*\*', r'\1', title)
        title_clean = re.sub(r'\s+', ' ', title_clean).strip().rstrip(';').strip()

        if rank <= 4:
            tier = 1
        elif rank <= 10:
            tier = 2
        else:
            tier = 3

        # If SKIP'd in the doc, prefer the FALLBACK_EMAILS address
        # (so the email is recorded in the YAML for reference) but keep
        # the SKIP status. The filter checks `is_skipped` separately,
        # not the email value, so SKIP'd profs are still auto-skipped
        # unless the user runs --include-missing.
        email = '' if is_skipped else raw_email.lower().strip()
        if is_skipped:
            # Keep the email field empty by default for SKIP'd profs;
            # we'll fill it from FALLBACK_EMAILS below.
            email = ''
        # Fallback: a few profs (CMU #3 Neubig, #10 Gormley, #21 Blum,
        # #25 Gibson) had no email in their dossier (the doc says
        # "TBD" or "LTI faculty page" or similar); we have them hardcoded
        # so the email is recorded in the YAML for reference.
        if email in ('', 'tbd', 'unknown', None) and rank in FALLBACK_EMAILS:
            email = FALLBACK_EMAILS[rank]

        rq = f"What is the most leveraged research direction from your {research_areas.split(',')[0].strip()} work for the next 18-24 months?" if research_areas else ''

        # For SKIP'd profs, intro is not required (and might not be parseable)
        # but we still need it as a non-empty string for the v2 schema
        # check in the renderer. Set a placeholder.
        if is_skipped and not intro:
            intro = f"(skipped — see notes) {prio_summary}"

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
            'is_skipped': is_skipped,
            'subject': subject if not is_skipped else '(skipped)',
            'intro': intro,
            'bullets': bullets,
            'research_question': rq,
            'notes': [
                f"HAND-TUNED v2 — full body (alignment template: {alignment_template})",
                f"Priority: {prio_summary}" if prio_summary else f"Priority: #{rank}",
                f"Key hook: {key_hook}" if key_hook else "",
                f"Send window: {send_window}" if send_window else "",
                "**SKIP** — marked skip in CMU_OUTREACH.md (Emeritus / Consulting / etc.)" if is_skipped else "",
            ],
        })
    return profs


# -----------------------------------------------------------
# YAML writer
# -----------------------------------------------------------
def write_yaml(out_path: Path, profs: list[dict]) -> None:
    profs.sort(key=lambda p: p['rank'])
    L = []
    L.append("# CMU.yaml — Professor outreach for Harsh Kashyap")
    L.append("# Program:  MS in Computer Science, Fall 2027")
    L.append("# Schema:   v2 — per-prof customisation with **bold** + *italic* + bullets")
    L.append("# Source:   00_Colleges/professor/CMU/CMU_OUTREACH.md (hand-crafted)")
    L.append("# Renderer: cli/email/send_professor.py — v2 path (intro + bullets + closing)")
    L.append("#")
    L.append("# Each prof entry has:")
    L.append("#   subject  — short natural subject (e.g. 'LLM Information Retrieval — research inquiry')")
    L.append("#   intro    — per-prof research paragraph (paper + 1 thing liked)")
    L.append("#   bullets  — 3-4 per-prof alignment bullets (hand-written in CMU doc)")
    L.append("#   alignment_template — one of 8 templates; for tracking only")
    L.append("#   notes    — internal hints (not in email body)")
    L.append("#")
    L.append("# The 90%-shared body (greeting, hope_line, background, closing, resume_prompt,")
    L.append("# thank_you, sign_off, signature) lives in `common` below.")
    L.append("")
    L.append("school: CMU")
    L.append("school_full: Carnegie Mellon University")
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
    L.append("  # === v2 sections (shared by all 58 profs) ===")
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
        L.append(f"    name: \"{p['name'].replace(chr(34), chr(92)+chr(34))}\"")
        L.append(f"    title: \"{p['title'].replace(chr(34), chr(92)+chr(34))}\"")
        L.append(f"    email: {p['email']}")
        L.append(f"    response_likelihood: \"{p['response_likelihood']}\"")
        L.append(f"    alignment_template: {p['alignment_template']}")
        if p.get('is_skipped'):
            L.append(f"    is_skipped: true")
        L.append("")
        L.append(f"    subject: \"{p['subject'].replace(chr(34), chr(92)+chr(34))}\"")
        L.append("")
        L.append("    intro: |")
        for sl in p['intro'].split('\n'):
            L.append(f"      {sl}" if sl.strip() else "")
        L.append("")
        L.append("    bullets:")
        for b in p['bullets']:
            # Escape any double quotes
            L.append(f"      - \"{b.replace(chr(34), chr(92)+chr(34))}\"")
        L.append("")
        L.append(f"    research_question: \"{p['research_question'].replace(chr(34), chr(92)+chr(34))}\"")
        L.append("")
        L.append("    notes:")
        for n in p['notes']:
            if n:
                L.append(f"      - \"{n.replace(chr(34), chr(92)+chr(34))}\"")
        L.append("")

    n_t1 = sum(1 for p in profs if p['tier'] == 1)
    n_t2 = sum(1 for p in profs if p['tier'] == 2)
    n_t3 = sum(1 for p in profs if p['tier'] == 3)
    n_tbd = sum(1 for p in profs if p['email'] in (None, '', 'TBD'))
    L.append("send_summary:")
    L.append(f"  total_profs: {len(profs)}")
    L.append(f"  tier_1: {n_t1}")
    L.append(f"  tier_2: {n_t2}")
    L.append(f"  tier_3: {n_t3}")
    L.append(f"  emails_missing: {n_tbd}")
    L.append("  alignment_distribution:")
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
    ap.add_argument('--src', type=Path, default=DEFAULT_SRC)
    ap.add_argument('--out', type=Path, default=DEFAULT_OUT)
    args = ap.parse_args()

    if not args.src.exists():
        sys.exit(f"Source not found: {args.src}")
    text = args.src.read_text(encoding='utf-8')
    profs = parse_doc(text)
    write_yaml(args.out, profs)


if __name__ == '__main__':
    main()
