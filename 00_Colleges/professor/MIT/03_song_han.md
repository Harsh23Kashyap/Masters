# #3 — SONG HAN ★★★★★

**Title:** Associate Professor of EECS (newly tenured 2025; promoted to Full Professor effective July 1, 2026 per MIT EECS announcement, though public bio currently lists Associate)
**Department:** EECS / CSAIL
**Lab:** MIT HAN Lab (https://hanlab.mit.edu)

## 1. Basic Information
- **Full name:** Song Han
- **Current title:** Associate Professor of EECS (newly tenured 2025)
- **Department:** EECS / CSAIL
- **Lab:** MIT HAN Lab (https://hanlab.mit.edu)
- **Office:** (not publicly listed)
- **University webpage:** https://www.eecs.mit.edu/people/song-han/
- **Personal webpage:** https://hanlab.mit.edu/songhan
- **Google Scholar:** https://scholar.google.com/citations?user=E0iCaa4AAAAJ
- **Twitter/X:** @songanlee (low activity)

## 2. Contact
- **Email:** songhan@mit.edu
- **Lab email:** (not publicly listed)
- **Assistant email:** (not publicly listed)

## 3. Research Summary
Song Han is the most-cited young researcher in efficient AI. He invented **Deep Compression** (2016, 13,329 citations — the most cited ISCA paper in 50 years) which made neural network compression by 10–50× without accuracy loss, and designed the **Efficient Inference Engine (EIE)** — the first hardware accelerator to exploit weight sparsity. He pioneered **TinyML** (running deep learning on microcontrollers) and **hardware-aware neural architecture search** (Once-for-All Network). Most recently, his work on **LLM quantization and acceleration** (SmoothQuant, AWQ, StreamingLLM) has been adopted by **NVIDIA TensorRT-LLM** and is used in every production LLM stack.

His innovations span pruning, quantization, parallelization, KV cache optimization, long-context learning, and multi-modal representation learning to minimize GenAI costs. He received best paper awards at ICLR'16, FPGA'17, and MLSys'24, the NSF CAREER Award, "35 Innovators Under 35" (MIT Tech Review), IEEE "AI's 10 to Watch," and the Sloan Research Fellowship.

**Methodologies:** PyTorch, TensorRT, custom CUDA kernels, TVM. Datasets: ImageNet, COCO, GLUE, MMLU, LongBench.

## 4. Major Research Areas
- Efficient AI (model compression, pruning, quantization)
- LLM Inference Acceleration (SmoothQuant, AWQ, StreamingLLM, LServe)
- ML Systems (TVM, hardware-software co-design)
- TinyML (MCUNet family)
- Hardware-aware NAS (Once-for-All, ProxylessNAS)

## 5. Current Research Projects
- **AWQ** (Activation-aware Weight Quantization) — 4-bit LLM quantization; adopted by NVIDIA TensorRT-LLM.
- **SmoothQuant** — accurate post-training quantization for LLMs.
- **StreamingLLM** — efficient long-context LLMs.
- **LServe** — efficient long-sequence LLM serving with unified sparse attention (MLSys 2025).
- **SVDQuant** — 4-bit diffusion models (ICLR 2025).
- **LEGO** — spatial accelerator generation (HPCA 2025).
- **Ladder-Residual** — parallelism-aware architecture for accelerating LLM inference (with Yoon Kim, Tri Dao, Ragan-Kelley).

## 6. Recent Publications
- **"LServe: Efficient long-sequence LLM serving with unified sparse attention"** (MLSys 2025) — 10,000+ token context at high throughput.
- **"SVDQuant: Absorbing outliers by low-rank components for 4-bit diffusion models"** (ICLR 2025).
- **"LEGO: Spatial accelerator generation and optimization for tensor applications"** (HPCA 2025).
- **"AWQ: Activation-aware weight quantization for on-device LLM compression and acceleration"** (MLSys 2024 Best Paper, 2,043 citations).
- **"SmoothQuant: Accurate and efficient post-training quantization for large language models"** (ICML 2023, 1,991 citations).
- **"Efficient streaming language models with attention sinks"** (ICLR 2024, 1,478 citations).
- **"Deep Compression"** (ICLR 2016, 13,329 citations — most cited ISCA paper in 50 years).
- **"EIE: Efficient Inference Engine on Compressed Deep Neural Network"** (ISCA 2016, 3,678 citations).

## 7. Landmark Papers
- **Deep Compression** (ICLR 2016) — foundational model compression.
- **AWQ** (MLSys 2024 Best Paper) — production LLM quantization.
- **SmoothQuant** (ICML 2023) — post-training quantization that works.
- **StreamingLLM** (ICLR 2024) — solved the long-context problem.

## 8. Current PhD Students
- (Many — HAN Lab is large; ~15-20 PhD students)

## 9. Funding
- NVIDIA (Academic Partnership Award, TensorRT-LLM collaboration)
- Amazon (Machine Learning Research Award)
- Meta (Faculty Award)
- Sony (Faculty Award)
- NSF CAREER Award
- Sloan Research Fellowship
- MIT Tech Review 35 Innovators Under 35

## 10. Future Research Direction
Continued focus on **inference cost reduction for LLMs**: better quantization (sub-4-bit), better serving infrastructure, long-context efficiency, multi-modal efficiency, on-device LLM. The direction is clear: making LLM inference cheap enough for ubiquitous deployment.

## 11. Master's Student Information
- **Supervises MS students?** Yes, large group.
- **Funds MS students?** Yes, via industry awards.
- **Confidence:** High — HAN Lab is one of the largest at MIT EECS.

## 12. Ideal Student
Strong systems + ML background. Comfortable with low-level optimization (CUDA, hardware). Production-engineering mindset. Has built something that runs at scale.

## 13. Research Alignment ★★★★★
- ML Systems → Han's entire career
- Backend Engineering → Every LLM deployment uses his quantization
- LLM → AWQ, SmoothQuant, StreamingLLM
- Java/Python/C++ → AWQ is C++/CUDA; SmoothQuant has Python APIs
- Cloud Infrastructure → TensorRT-LLM is the cloud LLM runtime

## 14. Personalized Email Hooks (20)
1. I used **AWQ in production** at Apple for on-device LLM compression — your work made my 4-bit LLM deployment possible.
2. **SmoothQuant** is what every production LLM stack uses for int8 inference.
3. **StreamingLLM** solved the long-context problem in a single elegant paper.
4. Your **Deep Compression** paper has 13,329 citations — it's the foundation of the entire model-compression field.
5. The **MCUNet** work on microcontrollers is the future of edge AI.
6. The fact that **AWQ is in NVIDIA TensorRT-LLM** is the highest-impact academic-to-production translation I know of.
7. The collaboration with **Yoon Kim on Ladder-Residual** shows your systems work is increasingly LM-focused.
8. The **Once-for-All** NAS work is the foundation of modern efficient model design.
9. **Sparse attention** + **KV cache optimization** are the right research directions for 2026+.
10. The 6.S965 *EfficientML.ai* lecture series you've published is the best resource I've found for learning the field.
11. The **LServe** long-sequence serving work is the most production-relevant systems research I've seen this year.
12. The fact that you've gone from compression-for-ImageNet to LLM-inference-in-NVIDIA-TensorRT-LLM in 8 years is the most successful academic-to-production arc I know.
13. Your **SVDQuant** work on diffusion models shows the techniques generalize beyond LLMs.
14. The **EIE accelerator** was the first hardware-aware design — that lineage continues in your recent LLM work.
15. The **TinyML** community you've built through 6.S965 and the EfficientML.ai series is inspiring.
16. The fact that your work touches *every* LLM deployment (TensorRT-LLM, llama.cpp, etc.) is unique.
17. The **Lego spatial accelerator** work shows you're still pushing on the hardware side too.
18. The **AWQ activation-aware** insight — quantize the *outlier* weights, not the activations — is a beautiful algorithmic insight.
19. Your **collaboration with Yoon Kim + Tri Dao + Ragan-Kelley** on Ladder-Residual shows the LLM systems community is converging.
20. As an SDE II at Amazon, I want to learn the systems-engineering side of LLM inference from the person who defined the field.

## 15. Personalized Questions
1. With AWQ in TensorRT-LLM, what's the next production gap — sparsity, KV cache, or something else?
2. How do you see **on-device LLM** and **cloud LLM** converging over the next 3 years?
3. For someone from a production background, what's the most valuable skill to develop for your group?
4. The Ladder-Residual work with Yoon Kim — is the future of LLM systems *joint* optimization across model + serving stack?
5. How do you weigh depth (e.g., a single quantization method) vs. breadth (e.g., full-stack serving) in your group's projects?
6. StreamingLLM's attention-sink idea — what's the next "obvious-after-the-fact" insight in LLM inference?
7. What role do you see for **Rust/C++** in your group's systems work vs. Python?
8. The **MCUNet** work on microcontrollers is the future of edge AI.
9. For someone joining your group with production backend experience, which project would benefit most from those skills?
10. How does HAN Lab prioritize between paper output and open-source releases (e.g., AWQ repo)?

## 16. SOP Paragraph
Song Han's work represents the production-engineering soul of the LLM revolution. Every LLM deployment I've seen at scale uses techniques from his lab — AWQ for quantization, SmoothQuant for post-training quantization, StreamingLLM for long context. As an SDE at Apple who deployed 4-bit LLMs on edge devices, I directly felt the impact of his research: AWQ in particular is the reason mobile LLMs are viable. The fact that his work has transitioned from "model compression for ImageNet" to "production LLM systems integrated into NVIDIA TensorRT-LLM" in under a decade is the most successful academic-to-production arc I've seen. My goal of building next-generation AI infrastructure aligns directly with his current focus on inference cost reduction. The HAN Lab is the right place to learn the systems-engineering side of modern AI.

## 17. Outreach Email (~220 words)
> Subject: AWQ in production at Apple → HAN Lab
>
> Dear Professor Han,
>
> I'm Harsh Kashyap, an incoming SDE II at Amazon and ex-Apple SWE. I deployed AWQ-based 4-bit LLM quantization on edge devices at Apple — your work directly shaped our inference stack. I'm applying to MIT EECS for Fall 2026 to deepen my systems-engineering skills for AI infrastructure.
>
> Your MLSys 2024 Best Paper on AWQ, the SmoothQuant line, and the recent LServe work (MLSys 2025) are exactly the systems direction I want to contribute to. The fact that AWQ is in NVIDIA TensorRT-LLM — and that Ladder-Residual (with Yoon Kim) shows you're now collaborating across the model + serving stack — tells me HAN Lab is the right place for the systems-meets-LLM work I want to do.
>
> Is there a 15-minute window in the next few weeks where I could discuss fit? I'm particularly interested in the long-context / KV-cache optimization direction.
>
> Best,
> Harsh Kashyap

## 18. Recent Activities
- **2025:** Promoted to Full Professor (effective July 1, 2025); newly tenured
- **2024:** MLSys 2024 Best Paper (AWQ)
- **2024:** ICLR Best Paper nominee (StreamingLLM)
- **2023:** ICML 2023 (SmoothQuant)
- **Multiple industry awards from NVIDIA, Amazon, Meta, Sony**

## 19. Research Timeline
- **BS Tsinghua → PhD Stanford** (advisor Bill Dally)
- **2015-2016:** Invented Deep Compression, SqueezeNet, EIE (top-5 most cited ISCA papers in 50 years)
- **2017:** Joined MIT as Assistant Professor
- **2017-2020:** Pioneered TinyML, MCUNet, ProxylessNAS, Once-for-All
- **2020-2023:** Shifted to LLM efficiency
- **2023-present:** SmoothQuant, AWQ, StreamingLLM, LServe, Ladder-Residual
- **2025:** Tenured

## 20. Research Philosophy
> "Deep Compression technique that 'lets powerful AI programs run more efficiently on low-power mobile devices.'" (MIT Tech Review on Han)

Han believes **efficiency is the enabler of ubiquity**. Every step in the compression → quantization → efficient inference chain is about making AI *deployable* on more devices, for more users, at lower cost.

## 21. Papers to Read Before Contacting
1. Deep Compression (ICLR 2016) — foundational, 13k citations
2. AWQ (MLSys 2024 Best Paper) — production 4-bit LLM
3. SmoothQuant (ICML 2023) — post-training quantization
4. StreamingLLM (ICLR 2024) — long-context
5. MCUNet (NeurIPS 2020) — edge AI

## 22. Outreach Cheat Sheet

| Field | Information |
|---|---|
| **Email** | songhan@mit.edu |
| **Research Summary** | Efficient AI, model compression, LLM inference acceleration; AWQ in NVIDIA TensorRT-LLM |
| **Main Interests** | Quantization, LLM serving, KV cache, edge AI, hardware-software co-design |
| **Best Paper** | Deep Compression (ICLR 2016, 13k citations); AWQ (MLSys 2024) |
| **Current Project** | LServe (long-seq LLM serving), Ladder-Residual |
| **Personalized Hook** | I deployed AWQ-based 4-bit LLMs on Apple edge devices |
| **Shared Interests** | LLM systems, inference acceleration, production engineering |
| **One Research Question** | What's the next production gap after AWQ — sparsity, KV cache, or something else? |
| **SOP Angle** | The Deep Compression → AWQ → TensorRT-LLM arc is the academic-to-production translation I aspire to |
| **Outreach Priority** | #3 |
| **Response Likelihood** | Very High — production AWQ user + Amazon connection |
