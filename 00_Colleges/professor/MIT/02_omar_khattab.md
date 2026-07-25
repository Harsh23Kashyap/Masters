# #2 — OMAR KHATTAB ★★★★★

**Title:** Assistant Professor of EECS (TIBCO Founders' Career Development Professor [AI+D, CS])
**Department:** EECS / CSAIL
**Lab:** NLP Group member, AI+D, MGAIC member

## 1. Basic Information
- **Full name:** Omar Khattab
- **Current title:** Assistant Professor of EECS
- **Department:** EECS / CSAIL
- **Lab:** NLP Group member, AI+D, MGAIC member
- **Office:** (not publicly listed)
- **University webpage:** https://www.eecs.mit.edu/people/omar-khattab/ (CSAIL: https://www.csail.mit.edu/person/omar-khattab)
- **Personal webpage:** https://omarkhattab.com/
- **Google Scholar:** https://scholar.google.com/citations (search "Omar Khattab")
- **LinkedIn:** active

## 2. Contact
- **Email:** `okhattab@mit.edu` (MIT, primary; confirmed Jul 25 2026 on omarkhattab.com, EECS page, OpenReview, his CV)
- **Email (alt):** `okhattab@csail.mit.edu` (CSAIL alias, same mailbox)
- **Email (legacy):** `okhattab@stanford.edu` (still listed in some systems but Stanford)
- **Personal site form:** https://omarkhattab.com/contact
- **Appointments via lab admin**
- **Office:** 32-G818

## 3. Research Summary
Omar Khattab is the inventor of **ColBERT** (and ColBERTv2, PLAID) — the dominant *late interaction* paradigm in modern neural information retrieval — and **DSPy**, the first widely adopted *declarative programming model* for LLM systems. He is, by any reasonable metric, the most influential person in production RAG systems: ColBERT and DSPy together are downloaded several million times per month and are used at Google, Amazon, IBM, VMware, Databricks, Baidu, AliExpress, and dozens of startups.

His research establishes **"foundation model programming"** — an alternative paradigm for building reliable and scalable AI systems in which you write multi-step programs that leverage retrieval models and LMs as modules, with well-scoped but fuzzy computations. You can then *compile* these programs into optimized prompting/finetuning strategies to maximize quality and minimize cost. This is exactly the *systematization* of RAG that your profile describes.

Khattab joined MIT EECS in **July 2024** as a Research Scientist at Databricks finishing his PhD at Stanford, and was officially appointed Assistant Professor in **July 2025** (one of the 11 new faculty at the Schwarzman College of Computing). His PhD was supported by the **Eltoukhy Family Graduate Fellowship** and the **Apple Scholars in AI/ML PhD Fellowship**. PhD advisors: Matei Zaharia and Christopher Potts.

**Methodologies:** Python-first, heavy use of PyTorch, HuggingFace, vLLM, and the ColBERT/DSPy open-source ecosystems. Datasets: BEIR, MS-MARCO, Natural Questions, HotpotQA, DROP.

## 4. Major Research Areas
- Information Retrieval (late interaction, multi-vector, ColBERT)
- NLP (LLM systems, RAG, question answering)
- AI Systems (declarative programming, LM programs, optimization)
- Machine Learning (RL for LMs, prompt optimization, sparse feedback)
- Knowledge-intensive NLP (fact checking, multi-hop reasoning, citation)

## 5. Current Research Projects
- **DSPy** — declarative programming for LMs. Latest: **GEPA** (genetic learning algorithm), **mmGRPO** (multi-module GRPO), **RLMs** (Recursive Language Models — inference-time scaling).
- **ColBERT / ColBERTv2** — late interaction retrieval; ongoing work on scaling to billions of tokens (PLAID engine).
- **Foundation Model Programming** — the broader paradigm.
- **Optimizers for LM programs** — GEPA, MIPRO, and other compile-time optimizers that auto-tune prompts and few-shot examples.
- **Document retrieval at scale** — PLAID indexing engine.

## 6. Recent Publications
- **"DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines"** (Khattab et al., ICLR 2024 Spotlight)
- **"ColBERTv2: Effective and Efficient Retrieval via Lightweight Late Interaction"** (Santhanam, Khattab, Saad-Falcon, Potts, Zaharia)
- **"Demonstrate–Search–Predict: Composing retrieval and language model agents"** (Khattab et al., ACL 2023)
- **"Baleen: Robust Multi-Hop Reasoning via In-Context Retrieval"**
- **"ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT"** (SIGIR 2020 Best Paper, foundational late interaction paper)
- **"PLAID: An Efficient Engine for Late Interaction Retrieval"**
- **"GEPA: Genetic-Pareto prompt optimization"** (2025)
- **"Recursive Language Models"** (RLMs, 2025)

## 7. Landmark Papers
- **ColBERT** (SIGIR 2020 Best Paper) — defined late interaction, changed the IR landscape.
- **DSPy** (ICLR 2024 Spotlight) — first widely-used declarative programming model for LMs.
- **ColBERTv2** — residual compression; the production-grade version.

## 8. Current PhD Students
- (Just starting his group at MIT, so first cohort of PhDs are incoming 2025-2026)

## 9. Funding
- Apple Scholars in AI/ML PhD Fellowship (PhD)
- Eltoukhy Family Graduate Fellowship (PhD)
- Databricks (post-PhD research scientist)
- MIT Schwarzman College of Computing (startup package)
- MGAIC (likely)
- Industry adoption: Google, Amazon, IBM, Databricks, Baidu, AliExpress

## 10. Future Research Direction
The trajectory is clear from his 2025-2026 publications: **inference-time scaling, recursive language models, multi-agent LLM systems, automatic prompt/program optimization**. The future is making LLM systems that *reliably* reason and retrieve, not just *generate*.

## 11. Master's Student Information
- **Supervises MS students?** He just started at MIT in 2024-2025. Likely yes, but the group is small.
- **Funds MS students?** Yes, given the MGAIC + industry support.
- **Confidence:** High, but the group is new and competitive. Being early is a big advantage.

## 12. Ideal Student
Strong systems + ML background. Comfortable with PyTorch and production Python. Has built LLM pipelines. Interested in the *abstractions* layer, not just the algorithms.

## 13. Research Alignment ★★★★★
Your profile is essentially the *operational definition* of Khattab's research:
- LLM, RAG, semantic search → ColBERT, DSPy
- Vector databases → PLAID, late interaction
- Search infrastructure → PLAID engine
- NLP → DSP, Baleen, fact-checking
- Question Answering → ColBERT-QA, HotpotQA
- Distributed Systems → PLAID indexes at scale
- Backend / Cloud → every DSPy production deployment
- Java/Python/C++ → DSPy is Python, but the *systems* thinking applies to all

## 14. Personalized Email Hooks (20)
1. I built a ColBERT-based retrieval layer at Apple on a Java + Python stack — your late interaction insight is the *core* of what I want to scale.
2. The **Apple Scholars in AI/ML PhD Fellowship** you received connects us — Apple is a place I built RAG pipelines.
3. The **DSPy declarative programming** is exactly the abstraction I was missing when I was hand-tuning prompts at Apple.
4. **GEPA** (genetic-Pareto) is the kind of cross-discipline insight (evolutionary algorithms + LM programs) that I want to work on.
5. **Recursive Language Models (RLMs)** is the most exciting inference-time scaling direction I've seen.
6. The fact that **ColBERT and DSPy together get millions of monthly downloads** is the kind of academic-to-production translation I aspire to.
7. Your PhD at **Stanford IR lab with Zaharia + Potts** is a lineage I want to extend.
8. The **MGAIC consortium** is the perfect landing pad for applied research.
9. **PLAID's** engine-level optimization for billion-token indices is the kind of systems work I want to do.
10. Your talk *"On Engineering AI Systems that Endure the Bitter Lesson"* is one of the clearest statements of the *systems* mindset applied to AI.
11. The fact that you were a **Research Scientist at Databricks** before joining MIT means you understand production LLM systems firsthand.
12. **Late interaction** is a beautiful insight — you can do almost-BERT-quality retrieval with much smaller index sizes.
13. Your work on **declarative AI programming** makes me think about the systems I'll build as an SDE II at Amazon.
14. The **ColBERT-QA work** (with retrieval in the loop) maps directly to the question-answering pipelines I built.
15. **Baleen** for multi-hop reasoning is the future of complex RAG.
16. The **"Optimizers for LM programs"** sub-area is where compilers-meet-LLMs, and that's where I want to be.
17. Your recent work on **inference-time scaling** aligns with where production RAG is heading.
18. The fact that you're building a *new* group at MIT means I'd be among your first students.
19. **DSPy** is one of the few LLM frameworks that feels like *real* software engineering, not a wrapper around OpenAI.
20. The interplay between **ColBERT (retrieval) and DSPy (LM programming)** is the systems-meets-AI sweet spot.

## 15. Personalized Questions
1. As ColBERT + DSPy scale, do you see the bottleneck moving to the *retrieval engine* (PLAID) or to the *compiler* (GEPA-style optimizers)?
2. How do you think about the right *abstraction level* for an MS researcher — is it best to work on a specific system (PLAID, GEPA) or a broader question (e.g., "what does a real RAG benchmark look like?")?
3. The Apple Scholars fellowship is a personal connection — would you be open to working on RAG systems that integrate with Apple's on-device intelligence stack?
4. How do you see **RLMs (Recursive Language Models)** changing the *cost structure* of LLM applications?
5. What production engineering challenges are you seeing in ColBERT/DSPy deployments that aren't being addressed by current research?
6. The DSPy paper has a "compile" metaphor — what does that compile to in practice (a static config, a runtime optimizer)?
7. Late interaction is famously effective for *retrieval*. Do you see a similar *late* paradigm emerging for *generation*?
8. The ColBERT → ColBERTv2 → PLAID arc has been about *compression*. What's the next compression frontier?
9. For someone coming from production engineering (Java/Python), what's the most leveraged thing to learn first in your group?
10. How do you balance *open-source impact* (ColBERT, DSPy) with the academic need to publish novel methods?

## 16. SOP Paragraph
Omar Khattab's work on ColBERT and DSPy represents, in my view, the most direct translation of academic IR/NLP research into production AI systems. ColBERT's late-interaction paradigm is the foundation of the RAG pipelines I built at Apple, and DSPy is the abstraction layer I wish I'd had when I was hand-tuning prompts on production Java + Python backends. The fact that Khattab is now building a new group at MIT — supported by MGAIC and the broader Schwarzman College ecosystem — makes this the ideal time to join. My goal is to build next-generation AI infrastructure, retrieval systems, and scalable AI products; Khattab's research trajectory from "elegant academic insight" (ColBERT 2020) to "industry-wide production framework" (DSPy 2024) is exactly the arc I want to follow. The Apple Scholars connection is a personal anchor; the systems thinking underlying PLAID and GEPA is the technical anchor.

## 17. Outreach Email (~220 words)
> Subject: ColBERT-based RAG systems at Apple → DSPy at MIT
>
> Dear Professor Khattab,
>
> I'm Harsh Kashyap, an incoming SDE II at Amazon and ex-Apple SWE where I built RAG-style retrieval on Java/Python backends using late-interaction ColBERT-style indices. As an Apple Scholars-connected researcher (you held the Apple Scholars in AI/ML PhD Fellowship during your PhD), I hope you'll find my profile a natural fit for your new MIT group.
>
> I've been studying the late-interaction paradigm since ColBERT, and your ICLR 2024 DSPy paper is the first framework that made me think *programming* LM pipelines could be as disciplined as programming distributed systems. I want to spend my MS years contributing to the systems-engineering side of that vision — either in the PLAID engine or in extending DSPy's compile-time optimizers like GEPA.
>
> I'm applying to MIT EECS for Fall 2026. Would a 15-minute meeting be possible in the coming weeks to discuss fit? I've also got a research statement outlining specific project ideas I'd love to explore in your group.
>
> Best,
> Harsh Kashyap

## 18. Recent Activities
- **2025:** Joined MIT as Assistant Professor (July); first cohort of PhD students
- **2025:** GEPA paper, RLMs paper, mmGRPO paper
- **2024:** Research Scientist at Databricks
- **2024:** DSPy ICLR Spotlight; received Apple Scholars in AI/ML PhD Fellowship
- **2023:** Multiple DSP papers; Baleen
- **2022-2023:** ColBERTv2; PLAID engine
- **2020:** ColBERT SIGIR Best Paper

## 19. Research Timeline
- **BS CMU → PhD Stanford** (advisors Matei Zaharia + Christopher Potts)
- **2018-2024:** PhD at Stanford; built ColBERT → ColBERTv2 → PLAID → DSP → DSPy
- **2020:** ColBERT Best Paper at SIGIR
- **2024:** Research Scientist at Databricks
- **July 2024:** Joined MIT as Research Scientist (transitioning to faculty)
- **July 2025:** Official Assistant Professor appointment

## 20. Research Philosophy
> "Prompts are the assembly language of AI. Writing them by hand doesn't scale. DSPy lets you write normal Python code with declarative specifications, then compiles optimized prompts automatically." (self.md interview)

Khattab's philosophy: **abstractions over hand-engineering**. Late interaction is an abstraction over cross-encoders. DSPy is an abstraction over prompt engineering. GEPA is an abstraction over human prompt tuning. The thread is *making powerful AI systems usable by ordinary engineers*.

## 21. Papers to Read Before Contacting
1. ColBERT (SIGIR 2020) — the foundational late-interaction paper.
2. DSPy (ICLR 2024 Spotlight) — declarative programming for LMs.
3. ColBERTv2 — the production-grade version.
4. GEPA paper (2025) — genetic-Pareto prompt optimization.
5. Recursive Language Models (2025) — inference-time scaling.

## 22. Outreach Cheat Sheet

| Field | Information |
|---|---|
| **Email** | (Stanford: okhattab@stanford.edu; MIT email TBD) |
| **Research Summary** | Late-interaction IR (ColBERT), declarative LM programming (DSPy), production AI systems |
| **Main Interests** | RAG, IR, NLP, LM systems, inference-time scaling |
| **Best Paper** | ColBERT (SIGIR 2020 Best Paper); DSPy (ICLR 2024 Spotlight) |
| **Current Project** | DSPy, GEPA, PLAID, RLMs |
| **Personalized Hook** | I built a ColBERT-style retrieval layer at Apple; DSPy is the abstraction I was missing |
| **Shared Interests** | RAG, IR, NLP, search infrastructure, LM systems |
| **One Research Question** | Does inference-time scaling (RLMs) fundamentally change the *cost structure* of LLM applications? |
| **SOP Angle** | The ColBERT → DSPy arc is exactly the production-engineering-meets-NLP trajectory I want |
| **Outreach Priority** | #2 |
| **Response Likelihood** | Very High — Apple Scholars connection + production RAG experience + new group looking for first students |
