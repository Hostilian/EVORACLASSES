# Ground Up final-exam alignment audit

Evidence checked on **2026-12-08**. This report scores the current deck and the original timed diagnostics. The [original audit](https://github.com/Hostilian/EVORACLASSES/blob/8ac413b5e3d6f89192fd93b1b0193b86a520d474/study/ground-up/Final-Exam-Alignment.md) records the prerevision scores.

The five courses have an established exam route and usable course material. The checked sources contain no January paper or question-by-question marking scheme. Statistics has the strongest task-style clues because its lecturer supplied illustrative questions from other units.

## Course file ranking

Alignment measures preparation across the audited topics. The evidence score below measures what the sources establish about the sitting. Actual coverage of January marks and the accuracy of predictions about individual questions are unmeasurable with the available evidence.

| Rank | Source deck | F/E cards | Core domains | Concepts | Applied Anki | Alignment | Exam evidence /12 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | [Web Technologies](01-web.txt) | 51/32 | 12 | 100% | 96% | **98%** | 4/12 |
| 2 | [Software Methods](02-methods.txt) | 44/25 | 10 | 100% | 95% | **98%** | 4/12 |
| 3 | [Human–Computer Interaction](05-hci.txt) | 54/35 | 9 | 94% | 100% | **97%** | 4/12 |
| 4 | [Probability & Statistics](03-statistics.txt) | 53/45 | 11 | 100% | 91% | **96%** | 5/12 |
| 5 | [Data Transformation](04-data.txt) | 46/30 | 8 | 94% | 100% | **96%** | 4/12 |

## Timed diagnostics

| Rank | Course section | Applied topic coverage |
|---:|---|---:|
| 1 | Data Transformation | 69% |
| 2 | Software Methods | 60% |
| 3 | Web Technologies | 58% |
| 4 | Human–Computer Interaction | 56% |
| 5 | Probability & Statistics | 32% |

[Final-Exam-Diagnostics.md](Final-Exam-Diagnostics.md) is the highest-value active practice file alongside the topic cards. Each section is a short authored drill with self-marking. Duration and points are local exercise settings.

## Asset roles

| Files | Exam-preparation role |
|---|---|
| Five course decks above | Primary recall and applied card bank, ranked by the same rubric. |
| [Final-Exam-Diagnostics.md](Final-Exam-Diagnostics.md) | Timed application, ranked separately by section. |
| [Evora-Ground-Up.tsv](Evora-Ground-Up.tsv) | Import copy of all five sets. The audit checks its 415 questions, answers and track mappings against the card source files. |
| [README.md](README.md), repository README and Anki import page | Navigation and study instructions. |
| [build.py](build.py), [validation.json](validation.json) | Export and integrity checks. |

## Method and uncertainty

- The syllabus, current lecturer materials and relevant prior examples define the topics before comparison with cards. The scored domains are equal-weight units chosen for this audit. Actual exam weights are unknown.
- Give concepts, applied cards and diagnostic questions separate 0–2 ratings. **0** means absent, **1** means partial or a single narrow example, and **2** means representative coverage at the listed topic level. These are qualitative ratings made from the mapped items.
- Alignment is **60% concepts + 40% applied Anki**. Diagnostics use their own 0–2 ratings. Catalog-only topics and project-only thresholds are excluded from the core denominator. The course sections show sensitivity when catalog-only topics are included.
- Evidence uses six equally weighted facets. **2** means confirmed for the current route or sitting, **1** means partial or indirect evidence, and **0** means unverified. A course title, project brief or earlier test can support preparation without establishing a January question or its marks.
- Every card was mapped. The reproducible checks cover the contents and export mapping. They do not measure correctness of every answer or a correlation to exam scores. A direct validation requires a released comparable paper and rubric, and should score methods and marks separately.
- The 604-card October bank was consulted for known overlap and gaps. Its coverage is outside the scoring denominator.

## Answer and card-design checks

The original audit spot-checked 43 answers, including box sizing, UML relationships, probability and inference calculations, join cardinality and SUS scoring. This revision makes Statistics card 47 self-contained with the sample size, mean and standard deviation. It preserves that card's original Anki note identifier. Find the added cards with `tag:exam_alignment_2026_12`.

[Exam gap drills](Exam-Gap-Drills.md) address the first five gaps using new scenarios.

## Web Technologies

Alignment including catalog-only topics is **82%**.

| January facet | Level | What is established | Source |
|---|---:|---|---|
| Route | 2 | Written exam route with a 60% exam and two 20% mandatory practical projects. | [Current teaching assessment rules](https://www.moodle.uevora.pt/2627/mod/page/view.php?id=14281) · [University Web programme](https://www.uevora.pt/estudar/cursos/licenciaturas?cod=9119&uc=INF13207L&v=plano-estudos) |
| Sitting | 1 | 11 January according to the current course calendar. Paper duration and permitted resources were unverified. | [Current Web Moodle course calendar](https://www.moodle.uevora.pt/2627/course/view.php?id=737) · [Current teaching assessment rules](https://www.moodle.uevora.pt/2627/mod/page/view.php?id=14281) |
| Topics | 1 | Lectures 01–16 are visible. The labels for F1 and F2 delimit continuous tests. | [Current Web lecture sequence 01–16, including F1 and F2 topic boundaries](https://www.moodle.uevora.pt/2627/course/section.php?id=7500) |
| Questions | 0 | No January question structure, model or comparable paper was found in the sources checked. | — |
| Marking | 0 | Written component weight and minimum exist; internal marking distribution is unverified. | — |
| Paper | 0 | January question text unavailable in the sources checked. | — |

Card references are one-based positions in the source file, counting only card rows. Q refers to the original timed diagnostic.

| Topic | Cards | Concepts / Applied / Q | Diagnostic | Evidence and gap |
|---|---|---:|---|---|
| Web, HTML and relative URLs | 1-8,78,79,80,82,83 | 2 / 2 / 1 | Q1 | [Current Web lecture sequence 01–16, including F1 and F2 topic boundaries](https://www.moodle.uevora.pt/2627/course/section.php?id=7500) |
| CSS selectors, box, layout and responsive design | 9-16,81 | 2 / 2 / 1 | Q1 | Old bank has more specificity and layout tracing. [Current Web lecture sequence 01–16, including F1 and F2 topic boundaries](https://www.moodle.uevora.pt/2627/course/section.php?id=7500) |
| Forms, request methods and validation | 17-21 | 2 / 2 / 2 | Q1 | [Current Web lecture sequence 01–16, including F1 and F2 topic boundaries](https://www.moodle.uevora.pt/2627/course/section.php?id=7500) |
| JavaScript, DOM and events | 22-29,31 | 2 / 2 / 0 | — | The mock covers async, with no independent DOM/array tracing question. [Current Web lecture sequence 01–16, including F1 and F2 topic boundaries](https://www.moodle.uevora.pt/2627/course/section.php?id=7500) |
| Promises, fetch, JSON and CORS | 26-27,30,32-33,37 | 2 / 2 / 2 | Q2 | [Current Web lecture sequence 01–16, including F1 and F2 topic boundaries](https://www.moodle.uevora.pt/2627/course/section.php?id=7500) |
| Client-side storage | 34-35,38,71-73 | 2 / 2 / 0 | — | Includes shape validation, missing data and bounded history. [Current Web lecture sequence 01–16, including F1 and F2 topic boundaries](https://www.moodle.uevora.pt/2627/course/section.php?id=7500) · [Web Lecture 08, client-side storage](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=14292) |
| Data visualisation | 36,39,67-70 | 2 / 2 / 0 | — | Includes chart choice, baseline, missing periods and axis interpretation. [Current Web lecture sequence 01–16, including F1 and F2 topic boundaries](https://www.moodle.uevora.pt/2627/course/section.php?id=7500) · [Web Lecture 09, data visualisation](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=14293) |
| HTTP server, Java and Spring MVC | 40-46 | 2 / 2 / 2 | Q3 | [Current Web lecture sequence 01–16, including F1 and F2 topic boundaries](https://www.moodle.uevora.pt/2627/course/section.php?id=7500) |
| Persistence, transactions, JDBC and JPA | 47-52 | 2 / 2 / 2 | Q3 | [Current Web lecture sequence 01–16, including F1 and F2 topic boundaries](https://www.moodle.uevora.pt/2627/course/section.php?id=7500) |
| Cookies, sessions and access control | 53-58 | 2 / 2 / 2 | Q4 | [Current Web lecture sequence 01–16, including F1 and F2 topic boundaries](https://www.moodle.uevora.pt/2627/course/section.php?id=7500) |
| Defensive Web concepts | 29,56,59-63 | 2 / 1 / 2 | Q4 | The cards apply only a subset of the controls they explain. [Current Web lecture sequence 01–16, including F1 and F2 topic boundaries](https://www.moodle.uevora.pt/2627/course/section.php?id=7500) |
| Full stack and Vaadin | 64-66,74-77 | 2 / 2 / 0 | — | Includes server-side events, service calls, validation feedback and display refresh. A longer runnable exercise remains useful. [Current Web lecture sequence 01–16, including F1 and F2 topic boundaries](https://www.moodle.uevora.pt/2627/course/section.php?id=7500) · [Web Lecture 16, full-stack and Vaadin](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=14301) |
| Requirements, usability and interaction quality (catalog only) | 8,19 | 1 / 1 / 1 | Q1 | Adjacent to posted practical skills; catalog wording is broader. [University Web programme](https://www.uevora.pt/estudar/cursos/licenciaturas?cod=9119&uc=INF13207L&v=plano-estudos) |
| Deployment, WebContainers and progressive Web apps (catalog only) | — | 0 / 0 / 0 | — | Current final inclusion unverified. [University Web programme](https://www.uevora.pt/estudar/cursos/licenciaturas?cod=9119&uc=INF13207L&v=plano-estudos) |
| Quality-of-service metrics and tools (catalog only) | — | 0 / 0 / 0 | — | Current final inclusion unverified. [University Web programme](https://www.uevora.pt/estudar/cursos/licenciaturas?cod=9119&uc=INF13207L&v=plano-estudos) |

## Software Methods

Alignment including catalog-only topics is **89%**.

| January facet | Level | What is established | Source |
|---|---:|---|---|
| Route | 2 | Normal written exam worth 60%, mandatory final project worth 40%. | [Current Software Methods rules and normal exam date](https://www.moodle.uevora.pt/2627/mod/page/view.php?id=18845) |
| Sitting | 1 | 8 January listed in current rules. January room, timing and permitted resources unverified. | [Current Software Methods rules and normal exam date](https://www.moodle.uevora.pt/2627/mod/page/view.php?id=18845) |
| Topics | 1 | Current lecture list includes UML, agile, configuration, Git, testing and JUnit. | [Current Software Methods lecture sequence 01–13](https://www.moodle.uevora.pt/2627/course/section.php?id=6668) · [University Software Methods programme](https://www.uevora.pt/estudar/cursos/cursos-formacao/oferta-atual-cursos-formacao?curso=3035&uc=INF13204L&v=plano-estudos) |
| Questions | 0 | December test announcement gives logistics only. No January format was found. | — |
| Marking | 0 | Exam component rules exist; question-level weights are unverified. | — |
| Paper | 0 | January question text unavailable in the sources checked. | — |

Card references are one-based positions in the source file, counting only card rows. Q refers to the original timed diagnostic.

| Topic | Cards | Concepts / Applied / Q | Diagnostic | Evidence and gap |
|---|---|---:|---|---|
| Software engineering and process models | 1-6,51-53 | 2 / 2 / 1 | Q4 | Contrasts iterative and incremental work and applies plan-driven versus adaptive choices. [Current Software Methods lecture sequence 01–13](https://www.moodle.uevora.pt/2627/course/section.php?id=6668) · [University Software Methods programme](https://www.uevora.pt/estudar/cursos/cursos-formacao/oferta-atual-cursos-formacao?curso=3035&uc=INF13204L&v=plano-estudos) · [Software Methods Lecture 09, agile development](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=18861) |
| Requirements, validation and traceability | 7-14,64,68 | 2 / 2 / 2 | Q1 | [Current Software Methods lecture sequence 01–13](https://www.moodle.uevora.pt/2627/course/section.php?id=6668) |
| UML context and use cases | 15-22,65,66 | 2 / 2 / 2 | Q2 | [Current Software Methods lecture sequence 01–13](https://www.moodle.uevora.pt/2627/course/section.php?id=6668) |
| Class diagrams, relationships and invariants | 23-28,67,69 | 2 / 2 / 2 | Q3 | [Current Software Methods lecture sequence 01–13](https://www.moodle.uevora.pt/2627/course/section.php?id=6668) |
| Sequence and activity diagrams | 29-34 | 2 / 2 / 1 | Q3 | The mock asks for a sequence, with no activity-diagram subtask. [Current Software Methods lecture sequence 01–13](https://www.moodle.uevora.pt/2627/course/section.php?id=6668) |
| Agile practices | 35-36,51-54 | 2 / 1 / 1 | Q4 | Practices an incremental goal. Broader agile practices can still be revised from the lecture. [Current Software Methods lecture sequence 01–13](https://www.moodle.uevora.pt/2627/course/section.php?id=6668) · [Software Methods Lecture 09, agile development](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=18861) |
| Configuration management | 38,55-58 | 2 / 2 / 0 | — | Practices release branching, reproducible build inputs and tracing artifacts to revisions. [Current Software Methods lecture sequence 01–13](https://www.moodle.uevora.pt/2627/course/section.php?id=6668) · [Software Methods Lecture 10, configuration management](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=18862) |
| Git and collaboration | 37,39-41,57 | 2 / 2 / 0 | — | [Current Software Methods lecture sequence 01–13](https://www.moodle.uevora.pt/2627/course/section.php?id=6668) · [Software Methods Lecture 10, configuration management](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=18862) |
| Testing, boundaries and test doubles | 42-44,46-50,59-60,62-63 | 2 / 2 / 2 | Q4 | [Current Software Methods lecture sequence 01–13](https://www.moodle.uevora.pt/2627/course/section.php?id=6668) · [Software Methods Lecture 12, software tests](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=37636) |
| JUnit syntax and assertions | 45,48-50,59-63 | 2 / 2 / 1 | Q4 | Writes JUnit assertions and tests observed behavior. The diagnostic still emphasizes test design. [Current Software Methods lecture sequence 01–13](https://www.moodle.uevora.pt/2627/course/section.php?id=6668) · [Software Methods Lecture 13, unit testing and JUnit](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=37635) |
| Design patterns and model-driven development (catalog only) | — | 0 / 0 / 0 | — | Broad programme topics with no equivalent in the current visible lecture list. [University Software Methods programme](https://www.uevora.pt/estudar/cursos/cursos-formacao/oferta-atual-cursos-formacao?curso=3035&uc=INF13204L&v=plano-estudos) |

## Human–Computer Interaction

Alignment including catalog-only topics is **97%**.

| January facet | Level | What is established | Source |
|---|---:|---|---|
| Route | 2 | Current Aula 2 assigns 40% to the exam and 60% to practical work. University HCI catalogue gives 55/45; current local teaching guidance is used here. | [Current HCI Aula 2, slides 2–3, exam route and assessment split](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=24720) · [University HCI programme, different component weighting](https://www.uevora.pt/estudar/cursos/licenciaturas?cod=L227&uc=INF13186L&v=plano-estudos) |
| Sitting | 1 | 14 January on Aula 2. Start time, room, duration and permitted resources unverified. | [Current HCI Aula 2, slides 2–3, exam route and assessment split](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=24720) |
| Topics | 1 | Aula 1–8 provide a course baseline. Project-specific thresholds belong to Phase 3. | [Current HCI lecture block, including Aula 1–8](https://www.moodle.uevora.pt/2627/course/section.php?id=6497) · [HCI Phase 3 practical brief](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=37341) |
| Questions | 0 | No January format was found. Aula 8 outlines design and evaluation methods, not a model exam. | — |
| Marking | 0 | Exam component weight exists; question-level marks are unverified. | — |
| Paper | 0 | January question text unavailable in the sources checked. | — |

Card references are one-based positions in the source file, counting only card rows. Q refers to the original timed diagnostic.

| Topic | Cards | Concepts / Applied / Q | Diagnostic | Evidence and gap |
|---|---|---:|---|---|
| Human factors, interfaces and accessibility | 1-7,35,37-38,80-83,84,87 | 1 / 2 / 1 | Q2 | Adds cognitive load and multimodal feedback. Broader device classes and perception theory are still lighter. [Current HCI lecture block, including Aula 1–8](https://www.moodle.uevora.pt/2627/course/section.php?id=6497) · [University HCI programme, different component weighting](https://www.uevora.pt/estudar/cursos/licenciaturas?cod=L227&uc=INF13186L&v=plano-estudos) · [HCI Aula 2, interaction and usability](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=24720) |
| Interaction models and errors | 41-49 | 2 / 2 / 0 | — | [Current HCI Aula 2, slides 2–3, exam route and assessment split](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=24720) · [Current HCI lecture block, including Aula 1–8](https://www.moodle.uevora.pt/2627/course/section.php?id=6497) |
| User research, interviews and task models | 8-15,50-57 | 2 / 2 / 2 | Q1 | [Current HCI lecture block, including Aula 1–8](https://www.moodle.uevora.pt/2627/course/section.php?id=6497) |
| Scenarios, usability goals and criteria | 46,58-62,85,88 | 2 / 2 / 1 | Q1, Q3 | [Current HCI lecture block, including Aula 1–8](https://www.moodle.uevora.pt/2627/course/section.php?id=6497) |
| Conceptual models, mapping and design heuristics | 4-7,18,20-22,35-36,39,63-65,68 | 2 / 2 / 2 | Q2 | Adds mapping, metaphors, constraints and design diagnoses. [HCI Aula 6, conceptual models, Norman and Nielsen design principles](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=37930) |
| Screen design, colour, typography and wording | 7,13,39,66-69 | 2 / 2 / 1 | Q2 | Adds typography, actionable messages and legibility testing. [HCI Aula 6, conceptual models, Norman and Nielsen design principles](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=37930) · [HCI Aula 7, screen design and prototyping](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=37931) |
| Prototype types, fidelity and paper design | 16-17,24,70-73 | 2 / 2 / 0 | — | Compares horizontal, vertical, paper and functional approaches against evaluation goals. [HCI Aula 7, screen design and prototyping](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=37931) |
| User evaluation, facilitation and metric interpretation | 19,23,25-33,40,52,57,60,62,76,79,86,89 | 2 / 2 / 2 | Q3, Q4 | Adds a dedicated task and outcomes for error recovery. [HCI Aula 8, user testing and heuristic evaluation](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=37932) |
| Heuristic inspection workflow, severity and evaluators | 18,20-22,74-79 | 2 / 2 / 1 | Q2 | Practices independent evaluators, severity, consolidation and follow-up checks. [HCI Aula 8, user testing and heuristic evaluation](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=37932) |
| Phase 3 metrics and thresholds (project only) | 25-34 | 2 / 2 / 2 | Q3, Q4 | Outcomes are explicitly project evidence; generic metric and test-design skills already count under user evaluation. [HCI Phase 3 practical brief](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=37341) |

## Probability & Statistics

Alignment including catalog-only topics is **96%**.

| January facet | Level | What is established | Source |
|---|---:|---|---|
| Route | 2 | The current FUC explicitly lists a final exam route. | [Current Statistics FUC, sections 5.2, 5.5 and p. 5](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=16389) |
| Sitting | 1 | 15 January, 09:00–13:00 in the FUC. Actual duration, aids and room unverified. October rules refer to the October test. | [Current Statistics FUC, sections 5.2, 5.5 and p. 5](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=16389) · [October continuous test logistics, materials and duration](https://www.moodle.uevora.pt/2627/mod/forum/discuss.php?d=4104) |
| Topics | 1 | Eight FUC modules give detailed scope evidence. No January topic-by-topic blueprint was found. | [Current Statistics FUC, sections 5.2, 5.5 and p. 5](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=16389) · [University Statistics programme](https://www.uevora.pt/estudar/cursos/licenciaturas?cod=L227&uc=MAT02354L&v=plano-estudos) |
| Questions | 1 | Two lecturer-posted collections from other units show plausible calculation, justification and SPSS-output exercises. | [Lecturer-posted illustrative probability examples from other units](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=27499) · [Lecturer-posted illustrative inference and SPSS examples from other units](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=36975) |
| Marking | 0 | Examples show answer expectations, with no January point allocation. | — |
| Paper | 0 | January question text unavailable in the sources checked. | — |

Card references are one-based positions in the source file, counting only card rows. Q refers to the original timed diagnostic.

| Topic | Cards | Concepts / Applied / Q | Diagnostic | Evidence and gap |
|---|---|---:|---|---|
| Probability rules, conditional probability and Bayes | 1-9,90,91,92,93,95,97,98 | 2 / 2 / 2 | Q1 | [Current Statistics FUC, sections 5.2, 5.5 and p. 5](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=16389) · [Lecturer-posted illustrative probability examples from other units](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=27499) |
| Random variables and distribution functions | 10-13,17-19,67-68 | 2 / 2 / 0 | — | Adds continuous interval and joint-mass interpretation. [Current Statistics FUC, sections 5.2, 5.5 and p. 5](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=16389) · [Lecturer-posted illustrative probability examples from other units](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=27499) |
| Joint and marginal distributions, covariance and correlation | 12,14,19-20,68 | 2 / 2 / 0 | — | Adds a new joint table with marginal, conditional and independence decisions. [Current Statistics FUC, sections 5.2, 5.5 and p. 5](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=16389) · [Lecturer-posted illustrative probability examples from other units](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=27499) |
| Moments and generating functions | 13,15-17,64,69,84-85,94,96 | 2 / 2 / 0 | — | Includes generating-function calculations, skewness and kurtosis. [Current Statistics FUC, sections 5.2, 5.5 and p. 5](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=16389) · [Lecturer-posted illustrative probability examples from other units](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=27499) |
| Named and sampling distributions and tables | 21-30,32-34,61-67,88 | 2 / 2 / 1 | Q2 | Adds uniform, memorylessness, without-replacement sampling and quantile-tail choice. [Current Statistics FUC, sections 5.2, 5.5 and p. 5](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=16389) · [Lecturer-posted illustrative probability examples from other units](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=27499) |
| Sampling, estimator properties, moments and likelihood | 31-38,70-72,89 | 2 / 1 / 0 | — | Adds normal-parameter estimates, estimator properties and efficiency comparison. Full likelihood derivations still need practice beyond the cards. [Current Statistics FUC, sections 5.2, 5.5 and p. 5](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=16389) · [Lecturer-posted illustrative inference and SPSS examples from other units](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=36975) |
| Means and one- or two-sample confidence intervals/tests | 39-48,52,73,78-79,81 | 2 / 2 / 1 | Q3 | Adds known-sigma and paired intervals and an independent two-group calculation. [Current Statistics FUC, sections 5.2, 5.5 and p. 5](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=16389) · [Lecturer-posted illustrative inference and SPSS examples from other units](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=36975) · [Moodle paired-samples SPSS exercise](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=37062) |
| Proportion and variance inference | 45,49-51,74,82,86-87 | 2 / 2 / 0 | — | Adds proportion margin and sample-size planning plus a chi-square variance interval. [Current Statistics FUC, sections 5.2, 5.5 and p. 5](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=16389) · [Lecturer-posted illustrative inference and SPSS examples from other units](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=36975) |
| Assumptions, inference errors and model checks | 40-45,52,55,75-78,80,83,88 | 2 / 2 / 1 | Q3, Q4 | Adds Shapiro–Wilk, Levene, power and contextual conclusions. [Current Statistics FUC, sections 5.2, 5.5 and p. 5](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=16389) · [Lecturer-posted illustrative inference and SPSS examples from other units](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=36975) |
| Sign, signed-rank and Mann–Whitney | 53-54,57-59 | 2 / 2 / 2 | Q4 | [Current Statistics FUC, sections 5.2, 5.5 and p. 5](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=16389) · [Lecturer-posted illustrative inference and SPSS examples from other units](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=36975) |
| Statistical software and reporting | 56,60,75-78,83 | 2 / 1 / 0 | — | Practices selecting a software-output row, checking assumptions, reporting uncertainty and interpreting the result. Live software work benefits from the lecturer's separate exercises. Interpreting supplied output is covered more fully than running an analysis from raw data. [Current Statistics FUC, sections 5.2, 5.5 and p. 5](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=16389) · [Lecturer-posted illustrative inference and SPSS examples from other units](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=36975) · [Moodle paired-samples SPSS exercise](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=37062) |

## Data Transformation

Alignment including catalog-only topics is **80%**.

| January facet | Level | What is established | Source |
|---|---:|---|---|
| Route | 2 | Final route is exam 50% and project 50% in the current assessment block. | [Current Data assessment block and exam schedule](https://www.moodle.uevora.pt/2627/course/section.php?id=8740) |
| Sitting | 1 | 5 January at 14:00, room 135, in Moodle. Duration, delivery and permitted resources unverified. | [Current Data assessment block and exam schedule](https://www.moodle.uevora.pt/2627/course/section.php?id=8740) |
| Topics | 1 | F1 notice lists four early areas. Later content is supported by course materials and practice sheets. | [Lecturer’s 29 October topics for the first continuous assessment](https://www.moodle.uevora.pt/2627/mod/forum/discuss.php?d=4168) · [Current Data teaching topics and exercises](https://www.moodle.uevora.pt/2627/course/view.php?id=965) · [University Data programme](https://www.uevora.pt/estudar/estudantes-ue/optativas-livres?curso=2614&uc=INF14387L) |
| Questions | 0 | The F1 notice identifies topics but gives no January task or question format. | — |
| Marking | 0 | Exam component weight exists; January question-level points are unverified. | — |
| Paper | 0 | January question text unavailable in the sources checked. | — |

Card references are one-based positions in the source file, counting only card rows. Q refers to the original timed diagnostic.

| Topic | Cards | Concepts / Applied / Q | Diagnostic | Evidence and gap |
|---|---|---:|---|---|
| Data types and measurement scales | 1-9,63,71,72,75 | 2 / 2 / 1 | Q1 | Extends examples to image, text, time-series and geospatial data. [Lecturer’s 29 October topics for the first continuous assessment](https://www.moodle.uevora.pt/2627/mod/forum/discuss.php?d=4168) · [Current Data teaching topics and exercises](https://www.moodle.uevora.pt/2627/course/view.php?id=965) |
| Data acquisition, sources and annotation | 9-11,15,56-58,60-62 | 2 / 2 / 0 | — | Adds sampling frames, sampling bias, annotation uncertainty and agreement. [Lecturer’s 29 October topics for the first continuous assessment](https://www.moodle.uevora.pt/2627/mod/forum/discuss.php?d=4168) · [Current Data teaching topics and exercises](https://www.moodle.uevora.pt/2627/course/view.php?id=965) · [Data lecture, acquisition and annotation](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=38282) |
| Data quality, missingness and outliers | 10-18,27,59,64-67,74 | 2 / 2 / 2 | Q1 | Adds quality dimensions, leakage from imputation, subgroup missingness and sensitivity to valid outliers. [Lecturer’s 29 October topics for the first continuous assessment](https://www.moodle.uevora.pt/2627/mod/forum/discuss.php?d=4168) · [Current Data teaching topics and exercises](https://www.moodle.uevora.pt/2627/course/view.php?id=965) · [Data lecture, missing values and outliers](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=38284) |
| Join validation, grouping and harmonisation | 19-28,73,76 | 2 / 2 / 2 | Q2 | Strong assignment transfer. The Week 4 brief is an assignment source. [Week 4 integration assignment](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=35762) · [Current Data teaching topics and exercises](https://www.moodle.uevora.pt/2627/course/view.php?id=965) |
| NLP processing and text representations | 29-39,68-69 | 2 / 2 / 1 | Q3 | Adds a worked bigram example. [7 December NLP practice](https://www.moodle.uevora.pt/2627/mod/page/view.php?id=38252) · [Current Data teaching topics and exercises](https://www.moodle.uevora.pt/2627/course/view.php?id=965) |
| LLM extraction and output validation | 40-42,47-48,50,62,70 | 2 / 2 / 2 | Q3 | Adds evidence-backed annotation and separate precision/recall calculations. [7 December NLP practice](https://www.moodle.uevora.pt/2627/mod/page/view.php?id=38252) · [Current Data teaching topics and exercises](https://www.moodle.uevora.pt/2627/course/view.php?id=965) |
| Ontologies and knowledge graphs | 43-46,49 | 2 / 2 / 2 | Q4 | [Current Data teaching topics and exercises](https://www.moodle.uevora.pt/2627/course/view.php?id=965) |
| Feature choices and interpreting results | 51-55,65,67,70 | 1 / 2 / 1 | Q4 | Adds sensitivity analysis and evaluating predicted labels. Broader numerical feature transformations are thin. [Current Data teaching topics and exercises](https://www.moodle.uevora.pt/2627/course/view.php?id=965) |
| Scaling, discretisation and attribute reduction (catalog only) | 51 | 1 / 0 / 0 | — | Feature definition is adjacent. Check current teaching before promoting catalog detail. [University Data programme](https://www.uevora.pt/estudar/estudantes-ue/optativas-livres?curso=2614&uc=INF14387L) |
| Image, spatial, time/frequency and convolution processing (catalog only) | — | 0 / 0 / 0 | — | The F1 notice covers recognition of data types. The broader processing techniques are catalog scope here. [University Data programme](https://www.uevora.pt/estudar/estudantes-ue/optativas-livres?curso=2614&uc=INF14387L) |
