# #1 — TIM KRASKA ★★★★★

**Title:** Professor of Electrical Engineering and Computer Science (Full Professor, effective July 1, 2026)
**Department:** EECS / CSAIL
**Lab:** Data Systems Group (co-lead), DSAIL (Data Systems and AI Lab), Everest@CSAIL
**Office:** 32-G914, 32 Vassar St, Cambridge, MA 02139

## 1. Basic Information
- **Full name:** Tim Kraska
- **Current title:** Professor of EECS (Full Professor, effective July 1, 2026)
- **Department:** EECS / CSAIL
- **Lab:** Data Systems Group (co-lead), DSAIL (Data Systems and AI Lab), Everest@CSAIL
- **Office:** 32-G914, 32 Vassar St, Cambridge, MA 02139
- **University webpage:** https://www.csail.mit.edu/person/tim-kraska
- **Personal webpage:** https://people.csail.mit.edu/kraska/
- **Google Scholar:** https://scholar.google.com/citations?user=biuxbRsAAAAJ
- **DBLP:** https://dblp.org/pid/k/TimKraska.html
- **LinkedIn:** https://www.linkedin.com/in/tim-kraska-19b9a31b9/
- **Twitter/X:** @TimKraska (low activity)

## 2. Contact
- **Email:** kraska@mit.edu
- **Lab email:** everest-info@csail.mit.edu
- **Assistant email:** not publicly listed

## 3. Research Summary
Tim Kraska is one of the most cited and most-cited-and-implemented database systems researchers of his generation. He pioneered **Learned Index Structures** (2018 SIGMOD paper, 1,584 citations, integrated into Google BigTable and RocksDB), which demonstrated that traditional B-trees, Bloom filters, and other index structures can be replaced or augmented with ML models trained on data distributions. He followed this with the **SageDB** vision (a learned database system), Tsunami (multi-dimensional learned index), Bao (learned query optimization — 2021 SIGMOD Best Paper, 418 citations), ALEX (updatable learned index, with Microsoft), Flow-Loss (learned cardinality), LEA (learned encoding), and BRAD (simplifying cloud data processing with ML).

His current focus has shifted to **agentic systems and LLMs for data-centric problems**. He co-directs the **MIT Generative AI Impact Consortium (MGAIC)**, the **Data Systems and AI Lab (DSAIL@CSAIL)**, and the **Everest@CSAIL** initiative. Everest's mission is to "establish the engineering principles for AI-driven data systems" with active projects on **Large-Scale Retrieval** and **A2rchi** — an open-source RAG framework for AI support systems that has been deployed at MIT (SubMIT system, multiple courses) and at CERN for particle physics data processing. He also co-leads MGAIC, MIT's $70M+ industry-funded consortium for generative AI.

He spent 5+ years as **Director of Applied Science at Amazon Web Services** before returning to MIT as a full-time faculty member, where his team's work directly informed **Amazon Redshift's AI-driven scaling and optimization** and the **Multi-Dimensional Data Layouts (MDDL)** feature.

**Methodologies and stack:** Heavily uses Python, C++, Java; builds systems on top of PostgreSQL, Spark, Ray, and increasingly LLM APIs (Anthropic, OpenAI). Benchmarks: SOSD (Search On Sorted Data) for learned indexes, end-to-end CardEst benchmarks, JOB, TPC-H. Datasets: mostly real production traces from Amazon and collaborators.

## 4. Major Research Areas
- ML for Systems (learned indexes, learned query optimization, learned schedulers)
- Agentic AI Systems (current focus, LLM-based data agents)
- Retrieval-Augmented Generation (A2rchi framework, large-scale retrieval)
- Databases (column stores, distributed, autonomous)
- Cloud Data Processing (BRAD — virtualized data infrastructure)
- Data Systems for AI / AI for Data (the bidirectional intersection)
- Algorithms with Predictions / ML-enhanced algorithms

## 5. Current Research Projects
- **A2rchi (Archi)** — RAG framework deployed at MIT and CERN. Open-source, low-barrier, private. With Prof. Christoph Paus (MIT Physics) and students. Used as SubMIT cluster support and as educational assistant for 8.01, 8.511, and other MIT courses.
- **Everest** — MIT initiative on "AI-driven data systems" with active Large-Scale Retrieval workstream.
- **BRAD** — virtualizing and automatically optimizing data infrastructure using learned indexing, scheduling, and query optimization insights.
- **MGAIC (MIT Generative AI Impact Consortium)** — Co-Director; industry-funded (Accenture, AMD, Boston Consulting Group, Google, IBM, etc.) for generative AI research translation.
- **DSAIL@CSAIL (Data Systems and AI Lab)** — Co-Director; industry-supported lab.

## 6. Recent Publications
- **"Bao: Making Learned Query Optimization Practical"** (SIGMOD 2021, 418 citations) — Bao replaces traditional query optimizers with a learned model. Best Paper.
- **"SageDB: A Learned Database System"** (CIDR 2019 / follow-on work, 256+ citations).
- **"Tsunami: A Learned Multi-dimensional Index for Correlated Data and Skewed Workloads"** (VLDB 2020) — extends learned indexes to multi-dim.
- **"ALEX: An Updatable Adaptive Learned Index"** (SIGMOD 2020, 493 citations) — with Microsoft Research.
- **"The Case for Learned Index Structures"** (SIGMOD 2018, 1,584 citations) — the foundational paper.
- **"Neo: A Learned Query Optimizer"** (VLDB 2019, 644 citations).
- **"MLbase: A Distributed Machine-learning System"** (CIDR 2013, 497 citations) — early distributed ML systems work.
- **"CrowdDB: Answering Queries with Crowdsourcing"** (SIGMOD 2011, 889 citations).
- **"Archi: AI Augmented Research Chat Intelligence"** (2024-2025) — deployed at MIT + CERN.

## 7. Landmark Papers
- **"The Case for Learned Index Structures"** (SIGMOD 2018) — 1,584 citations. Showed that indexes are "models" and can be learned. Now in BigTable and RocksDB.
- **"Bao"** (SIGMOD 2021 Best Paper) — practical learned query optimization that outperformed open-source and commercial optimizers.
- **"CrowdDB"** (SIGMOD 2011) — pioneered crowdsourcing-augmented queries.
- **"MLbase"** (CIDR 2013) — early distributed ML systems.

## 8. Current PhD Students
- Vikram Nathan (co-advised with Mohammad Alizadeh)
- Parimarjan Negi (co-advised with Alizadeh)
- Jialin Ding
- Ryan Marcus (recent grad → Google)
- Andreas Kipf
- Ibrahim Sabek
- Numerous others (DSAIL/Everest)

## 9. Funding
- Amazon (Director of Applied Science) — direct prior
- Google (Visiting Researcher at Brain/MLX)
- NSF CAREER Award
- Alfred P. Sloan Research Fellowship (2017)
- VMware Systems Research Award (2017)
- Air Force Young Investigator Award
- MIT MGAIC (Accenture, AMD, BCG, Google, IBM sponsors)
- DSAIL (industry consortium: Amazon, Google, Microsoft, Intel, Facebook, Hewlett-Packard, Huawei, Toyota, SAP, etc.)

## 10. Future Research Direction
Based on his recent public statements and project launches, the next 5 years will be dominated by:
- LLM agents that reason over data (agentic data systems, A2rchi evolution)
- Autonomous query optimization via LLMs (replacing the need for human DBAs)
- Self-driving cloud data infrastructure (BRAD generalization)
- Scaling retrieval to support agentic RAG over enterprise data

## 11. Master's Student Information
- **Supervises MS students?** Yes, frequently. His class 6.830 (Database Systems) is a feeder.
- **Funds MS students via RA?** Yes, through DSAIL industry consortium.
- **Hires RAs?** Yes, multiple per year.
- **Confidence:** High. Kraska actively recruits and has hired MS students in his group. His DSAIL lab is industry-funded and explicitly takes MS students.

## 12. Ideal Student
Background in: systems, databases, ML. Comfortable with Python, C++, and Java. Production engineering experience. Has built real systems that handle data at scale. The ideal student can both publish and ship.

## 13. Research Alignment ★★★★★
Every line of your profile maps onto Kraska's current research:
- LLM + RAG → A2rchi (RAG framework), Everest
- Search/Retrieval/Vector DB → Large-Scale Retrieval project
- Distributed Systems → DSAIL, BRAD
- Databases → SageDB, learned indexes, Bao
- ML Systems → learned query optimization
- Java/Python/C++ → all of the above
- Backend Engineering → production systems, A2rchi deployed at MIT+CERN
- Incoming SDE II at Amazon → **Kraska was literally Director of Applied Science at AWS**. He knows Amazon's engineering culture intimately and has direct relationships with senior Amazon engineering leadership.

## 14. Personalized Email Hooks (20)
1. Your **A2rchi framework** being deployed at MIT courses (8.01, 8.511) and at CERN for particle physics support is exactly the kind of RAG system I want to build at scale.
2. As an incoming SDE II at Amazon, I'd love to bring insights back from your group's work on **SageDB → Redshift integration**.
3. The **Bao learned query optimizer** work has parallels with the query-planning work I did at Apple.
4. The shift in your group's focus from ML-for-systems to **agentic systems + RAG** mirrors the trajectory I want for my own career.
5. The **Everest@CSAIL** "Large-Scale Retrieval" workstream directly maps to my interest in scaling RAG.
6. The **DSP (Demonstrate-Search-Predict) → DSPy** direction Khattab built on top of your group feels like the future of declarative AI programming.
7. I noticed that **Bao** is published alongside Alizadeh, Madden, and Stonebraker — the constellation of MIT data-systems people.
8. Your use of **MLX and Brain at Google** to develop the learned-index concept is the kind of academic-industry translation I want to do.
9. The **DSAIL industry consortium** (Amazon, Google, etc.) is exactly the kind of applied-research environment I want to be in.
10. Your group's work on **streaming/sketching algorithms** (Indyk, Karger co-authors) intersects with my interest in large-scale retrieval.
11. The **NSF CAREER Award** + **VLDB Early Career** + **Sloan** lineage shows you can shepherd a student through their early research career.
12. Your **CIDR MLbase 2013 paper** on distributed ML foreshadowed the current LLM inference serving world.
13. The **EOS** system you built (high-velocity streams) intersects with the kind of data engineering I did at Apple.
14. Your quote about Redshift's MDDL feature being directly informed by your work is a case study in academic-to-production translation.
15. The fact that **A2rchi integrates with Piazza, Slack, Mattermost, and email** shows a real systems-engineering mindset.
16. The **Everest** "establishing the engineering principles for AI-driven data systems" framing resonates with my applied-engineering background.
17. The recent hire of several Indyk and Karger group members into DSAIL is a sign of consolidation in the MIT data-systems world.
18. Your **Archi paper** notes that the system has been extended to Harvard — that kind of cross-institution deployment is unusual.
19. The **"BRAD: Simplifying Cloud Data Processing"** work has clear parallels with modern data-warehouse evolution.
20. The 6.830 (Database Systems) syllabus has been continuously updated to include the modern learned-systems work, and I'd love to be a TA.

## 15. Personalized Questions
1. As A2rchi scales to more domains, what are the bottlenecks you see in the retrieval layer — and how can learned indexes (your earlier work) help?
2. In your experience at AWS Redshift, what was the *biggest* technical reason that learned query optimization (Bao) succeeded in production while other learned systems papers stayed academic?
3. How do you see the boundary between *agentic data systems* and traditional *learned DBMS* (SageDB lineage) over the next 5 years?
4. The Everest "Large-Scale Retrieval" project feels like it could absorb LSH (Indyk) + ColBERT (Khattab) — is that the intent?
5. What production systems problems at Amazon or other DSAIL sponsors are *most* under-served by current academic ML-for-systems work?
6. How do you see the role of Java/Python/C++ in the next generation of MIT data systems — are we converging on one language?
7. For someone with my background (Java + Python backend), which of your current projects would have the most leverage from someone with my skill set?
8. The A2rchi deployment at CERN is fascinating — what does the retrieval corpus look like in that domain?
9. How do you weigh the trade-off between shipping a working system (A2rchi) vs publishing papers on novel algorithms?
10. As MGAIC co-director, what's the most interesting research direction that has emerged from industry collaboration that you wouldn't have discovered from academia alone?

## 16. SOP Paragraph
Tim Kraska's work represents the closest possible match to my career goals: building next-generation AI infrastructure, retrieval systems, and scalable AI products. His journey from "The Case for Learned Index Structures" — which fundamentally redefined what an index *is* — to the A2rchi RAG framework deployed at MIT and CERN, to his leadership of the MIT Generative AI Impact Consortium, traces the exact arc I want for my own career. The fact that he spent years as Director of Applied Science at Amazon Web Services, where his team's learned-systems work directly informed Redshift's AI-driven scaling, means he understands the engineering culture of the company I'm joining better than almost any other academic. His research groups (DSAIL, Everest) sit at the intersection of all five of my core interests: large language models, retrieval, distributed systems, databases, and ML systems. As an SDE at Apple who built RAG-style search infrastructure on Java + Python stacks, I want to spend my MS years contributing to systems that don't just *demonstrate* a 10% improvement on a benchmark but actually change how cloud data systems are built. Professor Kraska's group is the most direct path to that goal.

## 17. Outreach Email (~220 words)
> Subject: Incoming Amazon SDE II — interested in DSAIL/Everest MS research
>
> Dear Professor Kraska,
>
> I'm Harsh Kashyap, an incoming Software Development Engineer II at Amazon. I previously worked as an SDE at Apple, where I built RAG-style search infrastructure on Java + Python backends, and I did research under Professor Dennis Shasha at NYU on vector retrieval and semantic search.
>
> I read your SIGMOD 2018 paper "The Case for Learned Index Structures" when I was implementing an indexing layer at Apple — that work directly shaped how I thought about the boundary between systems and ML. Since then, I've been following the group's shift toward agentic systems, especially the A2rchi RAG framework deployed at MIT and CERN. As someone who has shipped retrieval systems in production, the *Large-Scale Retrieval* workstream at Everest@CSAIL is the most exciting research direction I've seen anywhere.
>
> I'm applying to MIT's MS in EECS for Fall 2026 and would value the chance to work on A2rchi or one of the Everest retrieval projects. I have strong Java/Python/C++ chops and production backend experience — I think I can contribute to the engineering side while learning the research methodology.
>
> Is there a 15-minute window in the next few weeks where I could ask a few questions?
>
> Best,
> Harsh Kashyap

## 18. Recent Activities
- **2026:** Promoted to Full Professor (effective July 1, 2026); co-director of MGAIC, DSAIL, Everest
- **2025:** Co-organizer of MIT Generative AI Impact Consortium launch
- **2024-2025:** A2rchi deployments to additional MIT courses, CERN
- **2021:** SIGMOD Best Paper Award (Bao)
- **2017:** Alfred P. Sloan Research Fellowship; VMware Systems Research Award
- VLDB Early Career Research Contribution Award

## 19. Research Timeline
- **2000s:** PhD at University of Heidelberg, then postdoc at MIT (worked with Michael Stonebraker on early data systems)
- **2011-2018:** Assistant/Associate Professor at Brown. Pioneered crowdsourcing queries (CrowdDB 2011), MLbase distributed ML (2013).
- **2014-2018:** Visiting Researcher at Google Brain/MLX, where he developed the learned-index concept.
- **2018:** Joined MIT as Associate Professor. "The Case for Learned Index Structures" becomes one of the most influential database papers of the decade.
- **2018-2024:** Built SageDB vision; Tsunami, ALEX (with Microsoft), Bao (SIGMOD 2021 Best Paper), Flow-Loss.
- **2019-2024:** Director of Applied Science at Amazon Web Services (parallel appointment). Work on Redshift MDDL.
- **2024-2025:** Shifted focus to agentic AI and RAG. Launched A2rchi, Everest, MGAIC, DSAIL.
- **2026:** Promoted to Full Professor.

## 20. Research Philosophy
> "Beyond our direct impact on industry, our work helped establish what is now widely known as *Algorithms with Predictions* or *ML-enhanced algorithms and data structures*." (people.csail.mit.edu/kraska)

The recurring philosophy: **systems that learn from data are better than hand-engineered systems**. Whether it's indexes, query optimizers, schedulers, or now RAG pipelines, the principle is the same. Kraska also emphasizes the *practical* — "Making Learned Query Optimization Practical" is the title of one of his most-cited papers, and A2rchi's deployment at MIT + CERN shows the production mindset.

## 21. Papers to Read Before Contacting
1. "The Case for Learned Index Structures" (SIGMOD 2018) — the foundational paper; shows his core insight that indexes are models.
2. "Bao: Making Learned Query Optimization Practical" (SIGMOD 2021) — shows how he translates theory to production; 2021 Best Paper.
3. "SageDB: A Learned Database System" (CIDR 2019) — articulates the long-term vision.
4. A2rchi / Archi paper (2024-2025) — shows the current RAG direction; the system that's deployed at CERN.
5. "MLbase: A Distributed Machine-learning System" (CIDR 2013) — his earlier distributed-ML work; useful to understand how the *distributed systems* side of his thinking has matured.

## 22. Outreach Cheat Sheet

| Field | Information |
|---|---|
| **Email** | kraska@mit.edu |
| **Research Summary** | ML for systems, learned DBs, agentic AI, RAG via A2rchi; ex-AWS Director |
| **Main Interests** | Agentic data systems, large-scale retrieval, learned indexes/query optimization |
| **Best Paper** | "The Case for Learned Index Structures" (SIGMOD 2018, 1,584 citations) |
| **Current Project** | A2rchi (RAG), Everest (AI-driven data systems), MGAIC |
| **Personalized Hook** | I implemented a learned-index layer at Apple after reading your SIGMOD 2018 paper; A2rchi's deployment at CERN is the kind of system I want to build |
| **Shared Interests** | LLM infra, RAG, distributed systems, databases, Java/Python/C++ |
| **One Research Question** | How do you see the boundary between agentic data systems and traditional learned DBMS over the next 5 years? |
| **SOP Angle** | The arc from learned indexes → A2rchi → MGAIC is exactly the trajectory I want for my career |
| **Outreach Priority** | #1 |
| **Response Likelihood** | Very High — Apple background directly relevant; A2rchi RAG focus matches LLM/IR profile perfectly; Amazon connection is the strongest possible industry tie |
