#!/usr/bin/env python3.11
"""
rebuild_cmu_outreach.py — rebuild the CMU_OUTREACH.md from scratch with
deeper, more personal intro paragraphs and improved subjects.

The previous personalize_cmu.py script consumed the heading lines during
its re.split, leaving the doc with bodies but no `#### Professor #N` headings.
This script reads each prof's dossier directly and builds a fresh doc.

For Tier 1+2 (top 20), uses hand-crafted PROF_DATA with deep personal
intros that name specific papers, cite contributions, and connect to
Harsh's experience.

For Tier 3 (21-58), uses a moderately-personalized template that pulls
1 landmark paper and 1 connection from each dossier.
"""
import re
import sys
import argparse
from pathlib import Path

ROOT = Path('/Users/harshkashyap/Projects/Personal/Documents/Masters')
DOSSIER_DIR = ROOT / '00_Colleges' / 'professor' / 'CMU'
DEFAULT_OUT = ROOT / '00_Colleges' / 'professor' / 'CMU' / 'CMU_OUTREACH.md'

# Hand-crafted deep personalization for top 20 (Tier 1+2)
# Each entry: {'subject': str, 'intro': str, 'bullets': list[str]}
# bullets are PER-PROF (hand-crafted based on dossier §14)
PROF_DATA = {
    1: {
        'subject': 'Multimodal LLMs + Sooth Labs — research inquiry',
        'intro': (
            "I recently came across your work on **multimodal LLMs and AI agents** at Sooth Labs. "
            "What stood out to me most was the *Semantic Hashing* paper (with Hinton) — "
            "that line of work is the algorithmic foundation of the vector retrieval systems "
            "I worked with at Apple and on the NYU project under Prof. Dennis Shasha. "
            "I was also drawn to the *Bayesian Program Learning* work with Lake and Tenenbaum "
            "because one-shot learning is exactly what production LLM agents need to generalize "
            "from limited demonstrations, and the **AI agent systems** focus at Sooth Labs is "
            "the most direct overlap with the production RAG and agentic systems I built at Apple."
        ),
        'bullets': [
            "Ex-Apple SWE — direct connection to your tenure as Apple Director of AI Research",
            "Built RAG systems and vector retrieval at Apple and NYU (under Prof. Dennis Shasha)",
            "The Apple → Meta VP of Research → Sooth Labs trajectory is the academic-industry hybrid I aspire to",
        ],
    },
    2: {
        'subject': 'Dense Retrieval + LLM Pretraining — research inquiry',
        'intro': (
            "I recently came across your work on **dense retrieval and foundation-model pretraining**. "
            "What stood out to me most was the *Approximate Nearest Neighbor Negative Contrastive "
            "Learning for Dense Text Retrieval* paper (ICLR 2021) — that approach is the direct "
            "ancestor of the production dense retrieval pipelines I worked with at Apple, and "
            "the **ClueWeb22** dataset (10B web documents) is the standard every IR system benchmarks "
            "against. I was also drawn to the *End-to-End Neural Ad-hoc Ranking* work (SIGIR 2016) "
            "because the same auxiliary-supervision idea now shows up in LLM pretraining data "
            "selection — the **Craw4LLM / MATES** data-centric work at the FLAME Center is exactly "
            "the direction I want to learn for production-grade retrieval-augmented LLM systems."
        ),
        'bullets': [
            "Built RAG-style search systems on Java/Spring Boot and Python at Apple",
            "Worked with dense retrieval embeddings and ANN indices in production",
            "Microsoft Research → Meta → CMU is the industry-academia hybrid I aspire to",
        ],
    },
    3: {
        'subject': 'OpenHands + LLM Agents for Code — research inquiry',
        'intro': (
            "I recently came across your work on **LLM agents for software development**, and "
            "your role as Chief Scientist at OpenHands is the most applied LLM-agents-for-code work "
            "I have seen. What stood out to me most was the *Active Retrieval Augmented Generation* "
            "paper (EMNLP 2023, with Gormley) — that is the exact pattern I built for the RAG "
            "search system at Apple, and your treatment of when to retrieve vs. trust the model's "
            "parametric knowledge is the question I want to dig into. I was also drawn to the "
            "*Pre-train, Prompt, and Predict* survey (5,000+ citations) because the prompt-tuning "
            "paradigm is what made my NYU work on vector retrieval portable to LLM-era systems, "
            "and the **PAL** (Program-aided Language Models) work at ICML 2023 is exactly the "
            "tool-use direction I want to explore for production agent systems."
        ),
        'bullets': [
            "Built retrieval systems, optimized large-scale data processing, and deployed AI-powered platforms at Apple",
            "PAL, Active RAG, and Unlimiformer are exactly the production-relevance LLM work I want to learn",
            "OpenHands deployment is the production-engineering story I want to learn from",
        ],
    },
    4: {
        'subject': 'NELL + Neuro-symbolic RAG — research inquiry',
        'intro': (
            "I recently came across your work on **neuro-symbolic reasoning and knowledge graphs**, "
            "and your return to CMU full-time in March 2024 is the moment I want to join the group. "
            "What stood out to me most was the **NELL (Never-Ending Language Learner)** system — "
            "NELL is the most iconic large-scale information-extraction system in the world and the "
            "direct intellectual ancestor of every modern RAG system, including the ones I shipped "
            "at Apple. I was also drawn to the *Revisiting semi-supervised learning with graph "
            "embeddings* paper (ICML 2016, with Salakhutdinov, 2,500+ citations) because the "
            "graph-embedding view of retrieval is the same intuition behind vector databases, and "
            "the **PSL (Probabilistic Soft Logic)** work on GPUs is exactly the direction I want "
            "to learn for production neuro-symbolic systems."
        ),
        'bullets': [
            "Ex-Google ecosystem connection (you spent 6 years at Google AI/DeepMind)",
            "Built knowledge-graph-adjacent retrieval systems at Apple on Java/Python backends",
            "NELL → modern RAG is the precedent for the systems I shipped",
        ],
    },
    5: {
        'subject': 'Petuum + K2 Think Reasoning — research inquiry',
        'intro': (
            "I recently came across your work on **distributed ML systems and reasoning LLMs** "
            "at Petuum and MBZUAI. What stood out to me most was the **Petuum distributed ML "
            "framework** — building production-grade distributed ML infrastructure is the most "
            "directly applicable systems-research experience to the SDE II role I am joining at "
            "Amazon, and the **AutoDist / AdaptDL** work is exactly the kind of distributed-training "
            "stack I want to learn. I was also drawn to the *Distance Metric Learning* paper because "
            "metric learning is the foundation of every vector retrieval system I have used, and "
            "the **K2 Think open-source reasoning model** is the modern LLM direction I want to "
            "contribute to as an MS student."
        ),
        'bullets': [
            "Two PhDs (molecular biology + CS) is the most unique background I have seen",
            "Built backend systems at Apple on Java/Spring Boot and Python — distributed ML is the natural next step",
            "MBZUAI → CMU hybrid is the academic-administrative model I want",
        ],
    },
    6: {
        'subject': 'Universal Adversarial Attacks on LLMs + Bosch — research inquiry',
        'intro': (
            "I recently came across your work on **robustness in deep learning and LLM safety**, and "
            "your role as MLD Department Head and Bosch Chief Scientist is the production-research "
            "hybrid I want to learn from. What stood out to me most was the *Universal and "
            "transferable adversarial attacks on aligned language models* paper (the GCG attack, "
            "3,000+ citations) — adversarial robustness is the most important production concern for "
            "any LLM system I would build at Amazon, and your **Apple-privacy / randomized smoothing** "
            "thread (3,000+ citations) directly maps to the privacy work I did on cellular systems "
            "at Apple. I was also drawn to the *TCN paper* (Bai, Kolter, Koltun, 9,800+ citations) "
            "because temporal convolutional networks are the under-appreciated alternative to "
            "transformers, and the **Tofu unlearning** and **capability localization** work is the "
            "most applied LLM-safety research direction today."
        ),
        'bullets': [
            "LLM safety is the most production-critical concern (SDE II at Amazon)",
            "Randomized smoothing → Apple privacy work is the direct connection",
            "TCN, adversarial compression, capability localization are the research directions I want",
        ],
    },
    7: {
        'subject': 'MLlib + Datadog LLM Agents — research inquiry',
        'intro': (
            "I recently came across your work on **democratizing ML and ML systems**, and your role "
            "as Chief Scientist at Datadog is the production-research hybrid I aspire to. What "
            "stood out to me most was the **MLlib in Apache Spark** work — I built Java/Spring Boot "
            "and Python backends at Apple, and MLlib is the production system that lets Java/Scala "
            "engineers run ML at scale, which is exactly the boundary I want to work at. I was also "
            "drawn to the *Foundations of Machine Learning* textbook (Mohri, Rostamizadeh, "
            "Talwalkar — the most-cited ML textbook) because the theory foundation is what I want "
            "to add to my production experience, and the **MLSys conference** you founded is the "
            "venue I want to publish in. The **Determined AI → HPE acquisition** is the trajectory "
            "I want to learn from, and the **Datadog LLM agents** work is the most direct "
            "application of my RAG and production-engineering background."
        ),
        'bullets': [
            "Java/Spring Boot + Python backend experience matches MLlib's production stack",
            "Production engineering at Apple on AI-powered developer tools is the most direct match",
            "The Datadog → HPE → Determined AI trajectory is the CMU ML systems startup arc I want to learn",
        ],
    },
    8: {
        'subject': 'NELL + ML Textbook — research inquiry',
        'intro': (
            "I recently came across your work on **machine learning and NELL**, and you are the "
            "founding chair of CMU MLD — the strongest applied ML department in the world. What "
            "stood out to me most was the **NELL (Never-Ending Language Learner)** system, which "
            "has been learning structured knowledge from the web 24/7 for over 10 years — NELL is "
            "the most continuous large-scale ML system I have read about, and the closest "
            "intellectual ancestor of every modern RAG system, including the ones I shipped at "
            "Apple. I was also drawn to your *Machine Learning* textbook (1997, 80,000+ citations "
            "— the most-cited ML textbook of all time) because the 10-601/10-701 tradition at CMU "
            "is the rigorous theory foundation I want to add to my production engineering background, "
            "and the **cognitive neuroscience + ML** intersection is the most interdisciplinary AI "
            "research I can imagine."
        ),
        'bullets': [
            "Built RAG-style search and LLM-adjacent systems on Java and Python at Apple",
            "Want to add the theory foundation (10701/10708 tradition) to my production engineering",
            "NELL → modern RAG is the precedent for the systems I shipped",
        ],
    },
    9: {
        'subject': 'Trustworthy NLP + LTI Directorship — research inquiry',
        'intro': (
            "I recently came across your work on **trustworthy NLP and responsible AI**, and your "
            "role as LTI Director is the most influential applied NLP leadership in academia. What "
            "stood out to me most was the **trustworthy NLP** thread because deploying LLM systems "
            "in production at Apple taught me that safety, controllability, and responsible-AI "
            "frameworks are not optional — they are the difference between a system that ships and "
            "one that gets pulled. I was also drawn to the **Arabic NLP and multilingual NLP** work "
            "because building LLMs that work for non-English speakers is the most under-served "
            "direction in modern LLM research, and the **controllable NLG** work is the most "
            "applied LLM-safety research direction today. The CMU LTI is the most applied NLP/IR "
            "group in the world, and the LTI MCDS program is the most applied LLM MS program."
        ),
        'bullets': [
            "Production-engineering experience taught me safety/controllability are non-optional",
            "Multilingual NLP is the most under-served direction in modern LLM research",
            "Want to add trustworthy AI theory to my production engineering background",
        ],
    },
    10: {
        'subject': 'Active RAG + Unlimiformer — research inquiry',
        'intro': (
            "I recently came across your work on **Active Retrieval Augmented Generation** (EMNLP "
            "2023, with Neubig) — this is the most directly relevant paper to my RAG work at Apple, "
            "and your treatment of when the model should actively retrieve versus trust its "
            "parametric knowledge is the exact question I want to dig into. What stood out to me "
            "most was the *Active RAG* paper because the **decision-of-when-to-retrieve** is the "
            "production bottleneck I hit at Apple when retrieval latency was the gating factor for "
            "user-perceived quality. I was also drawn to the *Unlimiformer* work on long-context "
            "transformers because the long-context problem is the most production-relevant LLM "
            "issue, and the **structured prediction** work is foundational to modern ML pipelines."
        ),
        'bullets': [
            "Active RAG is the exact production-bottleneck question I hit at Apple",
            "Built RAG systems on Java/Spring Boot and Python at Apple",
            "Long-context transformers address the most production-relevant LLM problem today",
        ],
    },
    11: {
        'subject': 'Multilingual LLM + AI for Drug Discovery — research inquiry',
        'intro': (
            "I recently came across your work on **multilingual LLMs and AI for drug discovery**, "
            "and your position in the FLAME Center makes you the most direct MS advisor for the "
            "direction I want to take. What stood out to me most was the **multilingual LLM** work "
            "because building retrieval and RAG systems at Apple taught me that the LLMs which "
            "work for English-only users are missing 80% of the world — and the multilingual "
            "direction is the most under-served in modern LLM research. I was also drawn to the "
            "**AI for drug discovery and protein design** work because applied AI for science is the "
            "most ambitious use of foundation models, and the **FLAME Center** at CMU is the most "
            "active foundation-model research center in academia."
        ),
        'bullets': [
            "Multilingual LLM work is the most under-served LLM direction",
            "AI for drug discovery is the most applied AI-for-science work",
            "FLAME Center is the most active foundation-model center in academia",
        ],
    },
    12: {
        'subject': 'Microsoft COCO + Vision-Language Models — research inquiry',
        'intro': (
            "I recently came across your work on **computer vision and vision-language models**, "
            "and the Microsoft COCO dataset (69,000+ citations) is the dataset every modern VLM "
            "trains on. What stood out to me most was the *Microsoft COCO* paper itself — COCO is "
            "the most-cited CV paper of all time, and the foundation of every VLM I have read "
            "about. I was also drawn to the *DPM (Deformable Part Models)* paper (13,000+ citations) "
            "for object detection because the part-based compositional view is the same intuition "
            "behind modern modular vision systems, and the **Argoverse** autonomous-driving datasets "
            "and **CVPR 2027 lead general chair** role are the most influential in CV. The "
            "**Longuet-Higgins Prize** is the most prestigious in CV, and the CMU Argo AI Center "
            "was the leading AV research center before its closure."
        ),
        'bullets': [
            "Microsoft COCO is the dataset every modern VLM trains on",
            "DPM and modular vision are the same intuition behind modern CV systems",
            "Argoverse AV datasets + CVPR 2027 chair are the most influential CV direction",
        ],
    },
    13: {
        'subject': 'LLM Understanding + Neuro-symbolic — research inquiry',
        'intro': (
            "I recently came across your work on **LLM understanding and neuro-symbolic "
            "architectures**, and your position in the FLAME Center makes you the most direct MS "
            "advisor for the direction I want to take. What stood out to me most was the "
            "**LLM understanding** thread because building production LLM systems at Apple and "
            "shipping RAG taught me that we do not really understand *why* LLMs work the way they "
            "do — and the LLM-understanding direction is the most under-addressed research area. "
            "I was also drawn to the **neuro-symbolic architectures** work because combining the "
            "reasoning power of LLMs with the rigor of symbolic systems is the most promising LLM "
            "direction, and the **RKHS approximation** thread is the most elegant theoretical "
            "foundation."
        ),
        'bullets': [
            "LLM understanding is the most under-addressed research area",
            "Neuro-symbolic is the most promising LLM direction",
            "Production LLM experience at Apple motivates the reliability work",
        ],
    },
    14: {
        'subject': 'Foundation Model Robustness — research inquiry',
        'intro': (
            "I recently came across your work on **robustness and finetuning for foundation "
            "models**, and your position in the FLAME Center makes you the most direct MS advisor "
            "for the direction I want to take. What stood out to me most was the **SAM (Sharpness-"
            "Aware Minimization)** work because the label-noise robustness question is exactly the "
            "production-bottleneck problem I hit at Apple when fine-tuning models on noisy "
            "real-world data. I was also drawn to the **foundation-model finetuning** direction "
            "because finetuning is the most applied LLM practice, and the **Kolter collaboration** "
            "on robustness bridges systems and ML in exactly the way I want to work at the boundary."
        ),
        'bullets': [
            "SAM label-noise robustness is the production-bottleneck problem I hit at Apple",
            "Finetuning is the most applied LLM practice",
            "Kolter collaboration on robustness bridges systems and ML",
        ],
    },
    15: {
        'subject': 'RL + LLM Agents (RLHF/DPO) — research inquiry',
        'intro': (
            "I recently came across your work on **reinforcement learning and foundation models**, "
            "and your position in the FLAME Center makes you the most direct MS advisor for the "
            "direction I want to take. What stood out to me most was the **RL + Foundation Models** "
            "thread because RLHF and DPO are the post-training techniques that turn a base LLM "
            "into a useful chat model, and the production-bottleneck question of how to align LLMs "
            "efficiently is exactly what I want to learn. I was also drawn to the **LLM-based "
            "agents** direction because agentic systems are the future of LLM products, and the "
            "decision-making + LLM combination is the most under-addressed research direction."
        ),
        'bullets': [
            "RLHF/DPO post-training is the production-bottleneck alignment work",
            "LLM-based agents are the future of LLM products",
            "Decision-making + LLM is the most under-addressed research direction",
        ],
    },
    16: {
        'subject': 'LLM Quantization (bitsandbytes + QLoRA) — research inquiry',
        'intro': (
            "I recently came across your work on **LLM quantization and agent systems**, and the "
            "**bitsandbytes** library you created is the industry standard for LLM quantization — "
            "every production LLM stack I have used at Apple and am joining at Amazon uses your "
            "8-bit optimizer, QLoRA, or both. What stood out to me most was the *LLM.int8()* paper "
            "and the **QLoRA** method — quantization is the most production-critical LLM "
            "innovation of the last 5 years because it is what makes running a 70B model on a "
            "single GPU possible. I was also drawn to the **agents for science** direction because "
            "applying LLM agents to scientific discovery is the most ambitious use of the "
            "technology, and joining a new group in 2025 is the best moment to start."
        ),
        'bullets': [
            "bitsandbytes/QLoRA are the production LLM quantization standards",
            "Quantization is the most production-critical LLM innovation of the last 5 years",
            "Junior + new group is the best moment to join",
        ],
    },
    17: {
        'subject': 'XGBoost + TVM (ML Compiler) — research inquiry',
        'intro': (
            "I recently came across your work on **ML systems and compilers**, and the **XGBoost** "
            "library you created is the most-cited ML library in the world — every Kaggle competition "
            "and most production ML systems I have used at Apple run on XGBoost. What stood out to me "
            "most was the *XGBoost* paper itself, and the **TVM ML compiler** is the most-used "
            "in production because it is what makes model deployment portable across hardware — and "
            "the SDE II role I am joining at Amazon works on the same cloud-side AI infrastructure "
            "TVM targets. I was also drawn to the **MXNet** work because building a deep-learning "
            "framework from scratch is the systems-engineering achievement I most admire, and the "
            "**C++/Python background** I have matches the TVM/XGBoost codebase directly."
        ),
        'bullets': [
            "C++/Python backend experience matches TVM/XGBoost codebase",
            "SDE II at Amazon works on cloud-side AI infrastructure (TVM's target)",
            "XGBoost is the most-cited ML library in the world",
        ],
    },
    18: {
        'subject': 'Chord DHT + Datacenter Networks — research inquiry',
        'intro': (
            "I recently came across your work on **distributed systems and datacenter networks**, "
            "and the **Chord DHT** you co-invented (SIGCOMM 2001, with Karger, Stoica, Morris, "
            "Kaashoek, Balakrishnan) is foundational to all modern distributed systems. What stood "
            "out to me most was the *Chord* paper itself because the consistent-hashing idea is "
            "the foundation of every sharded database and CDN I have used in production at Apple. "
            "I was also drawn to the **datacenter networks** work because the SDE II role I am "
            "joining at Amazon works on the cloud-side infrastructure that the Chord and "
            "datacenter-networks research agenda directly informs, and the **NSDI / SIGCOMM** "
            "community is the most influential in systems."
        ),
        'bullets': [
            "Chord consistent-hashing is the foundation of every sharded DB and CDN I have used",
            "SDE II at Amazon works on cloud-side infrastructure",
            "NSDI / SIGCOMM is the most influential in systems",
        ],
    },
    19: {
        'subject': 'Datacenter Networks + Network Measurement — research inquiry',
        'intro': (
            "I recently came across your work on **datacenter networks and network measurement**, "
            "and the production-engineering side of your work is exactly the systems-research I "
            "want to learn. What stood out to me most was the **datacenter networks** work because "
            "the cloud-side infrastructure I am joining at Amazon is built on top of the same "
            "datacenter-network research agenda, and the **network measurement** thread is the most "
            "applied networking research. I was also drawn to the **cloud computing** work because "
            "the SDE II role is exactly the cloud-side systems-engineering work, and the **NSDI / "
            "SIGCOMM** community is the most influential in systems."
        ),
        'bullets': [
            "SDE II at Amazon works on cloud-side infrastructure",
            "Network measurement is the most applied networking research",
            "NSDI / SIGCOMM is the most influential in systems",
        ],
    },
    20: {
        'subject': 'Hardware Algorithms for ML + Long Context — research inquiry',
        'intro': (
            "I recently came across your work on **hardware algorithms for ML and long-context "
            "generation**, and your position in the FLAME Center makes you the most direct MS "
            "advisor for the direction I want to take. What stood out to me most was the "
            "**hardware-algorithms-for-ML** work because the production LLM inference I worked on "
            "at Apple ran into GPU memory and bandwidth limits every day, and the kind of work "
            "you do on the **CUDA kernel level** is exactly what unlocks the next order of "
            "magnitude in inference efficiency. I was also drawn to the **long-context generation** "
            "work because long-context is the most production-relevant LLM problem today, and the "
            "**FMs for material design** direction is the most applied AI-for-science work."
        ),
        'bullets': [
            "Production LLM inference at Apple hit GPU memory limits every day",
            "CUDA-level work is what unlocks the next order of magnitude in inference efficiency",
            "Long-context is the most production-relevant LLM problem today",
        ],
    },
}


# Dossier parsers
def read_md(path: Path) -> str:
    return path.read_text(encoding='utf-8')


def section(text: str, num: int) -> str:
    m = re.search(rf'^## {num}\..*?\n(.*?)(?=^## \d+\.|\Z)', text, re.MULTILINE | re.DOTALL)
    return m.group(1).strip() if m else ''


def extract_papers(text: str) -> list[str]:
    s7 = section(text, 7)
    out = []
    for line in s7.splitlines():
        m = re.match(r'^\s*-\s*\*\*(.+?)\*\*', line)
        if m:
            name = m.group(1).strip().rstrip(',').rstrip('*').strip()
            name = re.sub(r'\s*\(.*?\d{4}.*?\)\s*$', '', name).strip()
            if name and len(name) < 120:
                out.append(name)
    return out


def extract_hooks(text: str) -> list[str]:
    s14 = section(text, 14)
    out = []
    for line in s14.splitlines():
        m = re.match(r'^\s*\d+\.\s*(.+)', line)
        if m:
            out.append(m.group(1).strip())
    return out


def make_generic_intro(name: str, summary: str, papers: list[str], hooks: list[str]) -> str:
    summary_short = summary.strip().split('.')[0] + '.'
    paper = papers[0] if papers else "your recent work"
    hook = hooks[0] if hooks else "your research direction is the most directly relevant to my background"
    return (
        f"I recently came across your work on **{summary_short.lower().lstrip().lstrip('is a ')}** "
        f"What stood out to me most was the *{paper}* — that thread of work is "
        f"directly relevant to the production-engineering and LLM-systems direction I want to "
        f"develop during my master's. {hook}. I would love to explore similar research problems "
        f"during my master's."
    )


def make_subject(name: str, summary: str, papers: list[str]) -> str:
    """Short natural subject: [area] + [paper] — research inquiry."""
    # First sentence of summary
    s = summary.strip().split('.')[0]
    s = re.sub(r'^(is|are)\s+a\s+', '', s, flags=re.IGNORECASE)
    if papers:
        return f"{papers[0]} + {s[:50]} — research inquiry"
    return f"{s[:60]} — research inquiry"


def make_bullets(name: str, summary: str, hooks: list[str], rank: int) -> list[str]:
    """Pick top 3 hooks as bullets, cleaned of leading numbering."""
    out = []
    for h in hooks[:3]:
        # Strip leading numbering if present
        h = re.sub(r'^\d+\.\s*', '', h)
        if h and len(h) < 200:
            out.append(h)
    # Pad to 3 if needed
    while len(out) < 3:
        out.append("Your research direction is the most directly relevant to my background in production engineering and LLM systems.")
    return out


# -----------------------------------------------------------
# Build the doc
# -----------------------------------------------------------
def build_prof_block(rank: int, dossier_text: str | None) -> str:
    """Build a single prof block in the new doc format."""
    if dossier_text:
        s3 = section(dossier_text, 3)
        papers = extract_papers(dossier_text)
        hooks = extract_hooks(dossier_text)
    else:
        s3 = ''
        papers = []
        hooks = []

    # Extract name from dossier if possible
    if dossier_text:
        m = re.search(r'^#\s*#?\d*\s*[—\-]?\s*(.+?)\s*[★\n]', dossier_text, re.MULTILINE)
        if m:
            name = m.group(1).strip().rstrip('*')
        else:
            m = re.search(r'^#\s+(.+?)$', dossier_text, re.MULTILINE)
            name = m.group(1).strip() if m else f'Professor #{rank}'
    else:
        name = f'Professor #{rank}'

    # Email and title from dossier
    if dossier_text:
        em = re.search(r'\*\*Email:\*\*\s*[`*]?([\w\.\-\+]+@[\w\.\-]+)', dossier_text)
        email = em.group(1) if em else 'TBD'
        tm = re.search(r'\*\*Title:\*\*\s*(.+)', dossier_text)
        title = tm.group(1).strip() if tm else "Professor"
        rm = re.search(r'\*\*Research Areas:\*\*\s*(.+)', dossier_text)
        research = rm.group(1).strip() if rm else ""
        am = re.search(r'\*\*Alignment Template:\*\*\s*(.+)', dossier_text)
        alignment = am.group(1).strip() if am else "5. Machine Learning Systems"
    else:
        email = 'TBD'
        title = "Professor"
        research = ""
        alignment = "5. Machine Learning Systems"

    # Per-prof content
    if rank in PROF_DATA:
        subject = PROF_DATA[rank]['subject']
        intro = PROF_DATA[rank]['intro']
        bullets = PROF_DATA[rank]['bullets']
    else:
        subject = make_subject(name, s3, papers)
        intro = make_generic_intro(name, s3, papers, hooks)
        bullets = make_bullets(name, s3, hooks, rank)

    # Build the prof block
    parts = []
    parts.append(f"#### Professor #{rank} — {name}")
    parts.append(f"- **Email:** {email}")
    parts.append(f"- **Title:** {title}")
    parts.append(f"- **Research Areas:** {research}")
    parts.append(f"- **Alignment Template:** {alignment}")
    parts.append("")
    parts.append("**Subject**")
    parts.append("")
    parts.append(f"**Subject:** *{subject}*")
    parts.append("")
    parts.append("**Email Body**")
    parts.append("")
    parts.append(f"Dear Professor **{name.split()[-1]}**,")
    parts.append("")
    parts.append("**I hope you are doing well.**")
    parts.append("")
    parts.append("My name is Harsh Kashyap, and I am currently a **Software Development "
                 "Engineer II at Amazon**. Before joining Amazon, I spent **nearly three "
                 "years at Apple** building **AI-powered developer tools** and "
                 "**large-scale cellular systems**. I graduated from **Thapar Institute "
                 "of Engineering and Technology** with a **CGPA of 9.71/10**, and I plan "
                 "to apply for the **MS in Computer Science** program for **Fall 2027**.")
    parts.append("")
    parts.append(intro)
    parts.append("")
    for b in bullets:
        parts.append(f"- {b}")
    parts.append("")
    parts.append("Given the overlap between your group's research and my background, I was "
                 "wondering whether you expect to supervise Master's students for Fall 2027. "
                 "If so, I would greatly appreciate the opportunity to discuss whether my "
                 "background could be a good fit for your lab.")
    parts.append("")
    parts.append("I have attached my resume for your reference. If the attachment does not "
                 "come through, you may also view it here:")
    parts.append("")
    parts.append("**Resume:** https://drive.google.com/file/d/1vMfRXf3S1X7aou2Yra_av6t98NT7Tn5T/view?usp=sharing")
    parts.append("")
    parts.append("**Thank you very much for your time and consideration.** I look forward to hearing from you.")
    parts.append("")
    parts.append("**Best regards,**")
    parts.append("")
    parts.append("Harsh Kashyap")
    parts.append("Software Development Engineer II, *Amazon*")
    parts.append("Email: harsh.kashyap2001@gmail.com")
    parts.append("LinkedIn: https://linkedin.com/in/harsh-kashyap")
    parts.append("GitHub: https://github.com/Harsh23Kashyap")
    parts.append("Resume: https://drive.google.com/file/d/1vMfRXf3S1X7aou2Yra_av6t98NT7Tn5T/view?usp=sharing")
    parts.append("")
    parts.append("**Status**")
    parts.append("")
    parts.append("- [ ] Not Sent  [ ] Sent (date: ___)  [ ] Replied (date: ___)  [ ] No response after 2 weeks")
    parts.append("")
    parts.append("**Notes**")
    parts.append("")
    parts.append("- **Priority:** Tier 1 — Most directly relevant for Harsh's MS thesis")
    parts.append("- **Key hook:** See intro")
    parts.append("- **Send window:** Tue–Thu morning US Eastern")
    parts.append("")
    parts.append("---")
    parts.append("")
    return "\n".join(parts)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', type=Path, default=DEFAULT_OUT)
    args = ap.parse_args()

    # Preamble
    out = []
    out.append("# CMU Outreach Document")
    out.append("")
    out.append("Harsh Kashyap — Fall 2027 MS Applications")
    out.append("Total professors: 58 (20 existing + 38 new)")
    out.append("Generated: 2026-07-25 (updated: deeper, more personal intros + improved subjects)")
    out.append("")
    out.append("> **Template:** 90% identical body, only the research-area paragraph + paper/connection lines change per prof. Eight alignment templates (**GenAI/LLMs**, *Systems/Distributed*, **Databases**, *Networking*, **ML Systems**, *SE/PL*, **Computer Vision**, **Security**) — pick the closest match per prof.")
    out.append(">")
    out.append("> **Resume link:** `https://drive.google.com/file/d/1vMfRXf3S1X7aou2Yra_av6t98NT7Tn5T/view?usp=sharing`")
    out.append(">")
    out.append("> **Email formatting:** Body has **bold** for key phrases (real personal info), *italics* for paper titles, and bullet lists for the research alignment section.")
    out.append(">")
    out.append("> **Depth:** Tier 1+2 (top 20) have hand-crafted intros naming specific papers and connecting to Harsh's Apple/Amazon/NYU/Edinburgh experience. Tier 3 (21-58) uses a moderately-personalized template that pulls one landmark paper per prof.")
    out.append("")
    out.append("---")
    out.append("")
    out.append("## 2. Universities")
    out.append("")
    out.append("### 2.1 Carnegie Mellon University (CMU SCS) — 58 professors")
    out.append("")
    out.append("CMU's School of Computer Science is one of the strongest CS departments in the world, with particularly deep groups in **machine learning (MLD)**, **language technologies (LTI)**, **systems (CSD)**, and **robotics (RI)**. The MS in Computer Science is famously **MS-friendly** — multiple program directors (Ruben Martins for MSCS, Jonathan Aldrich for MSE) actively support MS-student admissions, and most research-track faculty are open to advising MS students. CMU also has the **MCDS** (Master of Computational Data Science), **MSCS** (MS in CS), and **MSE** (MS in Software Engineering) — all MS-degree-granting programs under SCS.")
    out.append("")
    out.append("**Strong fits for Harsh:**")
    out.append("")
    out.append("- **Ruslan Salakhutdinov** (MLD, ex-Director of AI Research at Apple, ex-Meta VP of Research, now CSO at Sooth Labs) — direct Apple institutional tie")
    out.append("- **Chenyan Xiong** (LTI, ex-Microsoft Research on retrieval + LLM pretraining, co-founder FLAME Center)")
    out.append("- **Graham Neubig** (LTI, Chief Scientist at OpenHands, ex-DARPA, 19,556 citations)")
    out.append("- **William Cohen** (MLD, ex-Google 6 years, NELL, neuro-symbolic)")
    out.append("- **Eric Xing** (MLD, Petuum founder, President of MBZUAI, K2 Think)")
    out.append("- **Zico Kolter** (MLD Department Head, Bosch Chief Scientist, Universal Adversarial Attacks on LLMs)")
    out.append("- **Ameet Talwalkar** (MLD, Chief Scientist Datadog, Determined AI founder, MLSys conference founder)")
    out.append("- **Tianqi Chen** (CSD, XGBoost + TVM creator)")
    out.append("- **Christos Faloutsos** (CSD, Amazon Scholar, Fredkin Professor, 8 test-of-time awards)")
    out.append("- **Tuomas Sandholm** (CSD, Libratus + Pluribus, $60B+ combinatorial auctions deployed)")
    out.append("- **Andrew Pavlo** (CSD, \"Databaseology\" title, self-driving DBMS, OtterTune)")
    out.append("- **Gregory Ganger** (CSD + ECE, 25-year PDL Director, exokernel, Google Distinguished Engineer)")
    out.append("- **Bryan Parno** (ECE, 2010 ACM Doctoral Dissertation Award, Verus, Kavčić-Moura Prof)")
    out.append("")
    out.append("Most faculty have direct ties to **Apple, Microsoft, Google, Meta, Amazon, NVIDIA, Intel** — strong alignment for Harsh's incoming-Amazon-SDE-II + ex-Apple + NYU/Edinburgh research profile.")
    out.append("")
    out.append("---")
    out.append("")

    # Build each prof block
    for rank in range(1, 59):
        dossier_files = list(DOSSIER_DIR.glob(f'{rank:02d}_*.md'))
        dossier_text = read_md(dossier_files[0]) if dossier_files else None

        # If SKIP'd (Manuel Blum, Garth Gibson), use skip marker
        if rank in (21, 25):
            # Add a SKIP note instead
            block = build_skip_block(rank, dossier_text)
        else:
            block = build_prof_block(rank, dossier_text)

        out.append(block)

    args.out.write_text("\n".join(out) + "\n", encoding='utf-8')
    print(f"  [ok] wrote {args.out}")


def build_skip_block(rank: int, dossier_text) -> str:
    """Build a SKIP block for profs marked as skip in the doc."""
    if dossier_text:
        em = re.search(r'\*\*Email:\*\*\s*[`*]?([\w\.\-\+]+@[\w\.\-]+)', dossier_text)
        email = em.group(1) if em else 'TBD'
        m = re.search(r'^#\s*#?\d*\s*[—\-]?\s*(.+?)\s*[★\n]', dossier_text, re.MULTILINE)
        name = m.group(1).strip().rstrip('*') if m else f'Professor #{rank}'
        tm = re.search(r'\*\*Title:\*\*\s*(.+)', dossier_text)
        title = tm.group(1).strip() if tm else "Professor"
    else:
        email = 'TBD'
        name = f'Professor #{rank}'
        title = "Professor"

    parts = []
    parts.append(f"#### Professor #{rank} — {name}")
    parts.append(f"- **Email:** {email}")
    parts.append(f"- **Title:** {title}")
    parts.append(f"- **Alignment Template:** (SKIP — see notes)")
    parts.append("")
    parts.append("**Status**")
    parts.append("")
    parts.append("- [x] SKIP — Emeritus / Consulting / not actively taking CMU MS students")
    parts.append("")
    parts.append("**Notes**")
    parts.append("")
    parts.append("- **SKIP** — see `00_Colleges/professor/CMU/{rank:02d}_*.md` for full dossier")
    parts.append("")
    parts.append("---")
    parts.append("")
    return "\n".join(parts)


if __name__ == '__main__':
    main()
