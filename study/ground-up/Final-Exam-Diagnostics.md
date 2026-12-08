# Five final-exam diagnostics

Take one 30–40 minute block at a time without notes. Each block contains 20 marks. Cover the worked answers below each block before starting. The marks and time are for practice.

Use the [alignment audit](Final-Exam-Alignment.md) for topic coverage and the [gap drills](Exam-Gap-Drills.md) for follow-up practice. In the Statistics one-sample t exercise, assume a roughly normal population or evidence that the t procedure is appropriate.

## Web Technologies · 20 marks

1. **5 marks.** Sketch HTML for an accessible room search form with capacity and a building choice. Use the correct method for a read-only search. Explain server validation and one responsive layout decision.
2. **5 marks.** Write pseudocode for searching using fetch. Display an empty result, a network failure and an HTTP error. Explain why a request to a second domain may be readable in one browser context but not another.
3. **5 marks.** Trace a successful Spring request to create a booking from controller to storage and back. Explain where JPA and Spring Data can help and where a transaction is needed.
4. **5 marks.** A student is logged in and tries to modify another person's booking. Explain how the browser, session and server enforce the policy. State one defensive measure for each of user-supplied text and database input.

**Marking.** 1 → 1 each for GET, labeled capacity with name/range, labeled building with name, server validation, and responsive behavior. 2 → 1 for request parsing, checking response.ok, treating an empty array as a valid state, catching network/parse errors, and identifying scheme/host/port origin plus server CORS policy. 3 → 1 each for HTTP/controller, service validation, repository and persisted entity, atomicity across related writes, and 201 for creation. 4 → 1 each for cookie carrying a session identifier, lookup of valid session, object-level authorization, textContent or context-appropriate output handling, and parameterized database input.

## Software Methods · 20 marks

1. **5 marks.** For a university booking system, write one user requirement, two measurable system requirements and two acceptance checks.
2. **5 marks.** Draw actors and boundary and write the main/alternative flows for requesting and approving a space. Explain what happens if two bookings overlap.
3. **5 marks.** Draw classes Account, Space, Booking and ReservationSeries with appropriate multiplicities and one invariant. Draw a sequence for approve versus reject.
4. **5 marks.** Plan one incremental delivery and design two deterministic JUnit checks that cover time boundaries and authorization.

**Marking.** 1 → 1 per user-level goal, each concrete rule and each acceptance check. 2 → 1 each for boundary, actor roles, valid main flow, realistic alternative, and rechecking conflict at approval. 3 → 1 for account relationship, 1 for space, 1 for optional series, 1 for a specific invariant, 1 for guarded sequence messages. 4 → 1 for incremental feedback and 2 per test for controlled setup and explicit assertion. Example tests use an injected clock and a manager from another department.

## Probability and Statistics · 20 marks

1. **5 marks.** In a shipment 10% are defective. A check flags 80% of defective and 5% of good items. Find P(flag) and P(defect given flag).
2. **5 marks.** Let X be the number of successes in four independent trials with p=0.25. Calculate P(X≥1), mean and variance.
3. **5 marks.** A sample of 25 independent observations has mean 54 and SD 10. Test whether the population mean differs from 50 at 5%. Use t*=2.064 and also report the 95% interval.
4. **5 marks.** The same users rate a tool on a 1–5 scale before and after a redesign, with skewed differences. Choose a matching rank-based procedure and explain what the results can support. Give the procedure for two independent groups instead.

**Worked answers.** 1 → 0.1×0.8=0.08; 0.9×0.05=0.045; total 0.125; posterior 0.08/0.125=0.64. One mark per component and one for interpreting within flagged items. 2 → binomial (1); 1−0.75⁴≈0.6836 (2); mean 1 (1); variance 0.75 (1). 3 → two-sided null/alternative (1); SE=2 and t=2 with df 24 (2); fail to reject since 2<2.064 (1); interval [49.872,58.128] (1). 4 → pair the observations (1); sign test as a direction-only option with ordinal and skew concerns (1); handle ties explicitly (1); report direction and evidence with assumptions (1); Mann–Whitney for independent groups, with interpretation caveats (1).

## Data Transformation and Analysis · 20 marks

1. **5 marks.** A municipality-year row contains a zero, an empty cell and an extreme price. Describe how to profile each and how to document decisions.
2. **5 marks.** A base table has keys A-2024, B-2024 and C-2024. The right table has A-2024 twice and D-2024 once. List outer-audit key categories, the edge case in a plain left join, and the pandas check that catches the issue.
3. **5 marks.** From “Arrenda-se T2 em Beja; 72 m²; 640 euros/mês”, design an extraction record and pick the right representation for an unmentioned garage. Explain one use of POS or NER and one LLM validation rule.
4. **5 marks.** Explain how listing observations could be represented as ontology terms plus graph facts. Describe one source of temporal leakage and a defensible evaluation split for prediction.

**Marking.** 1 → 1 each for zero preserved, missing distinguished, extreme value checked against context, reproducible rule, and count/decision log. 2 → both A, left-only B/C, right-only D (3); left join emits four rows due to A expansion (1); validate='one_to_one' catches duplicate keys (1). 3 → extract T2, Beja, 72, 640 EUR monthly with evidence (2); garage null (1); POS or NER use (1); schema or evidence validation (1). 4 → class/property definitions (1); two valid triples (2); future-derived feature leakage (1); train earlier/test later with train-only fitting (1).

## Human–Computer Interaction · 20 marks

1. **5 marks.** Plan one neutral interview and turn its possible evidence into a task flow. Explain what would justify updating a persona.
2. **5 marks.** Diagnose a mobile list where status depends only on color and tapping a point gives no feedback. Propose changes and evaluation methods.
3. **5 marks.** Plan a pilot and a final comparison for the three-touch requirement. Define a task, completion criterion, time and failure handling.
4. **5 marks.** A study reports 18 of 20 tasks completed and a SUS answer pattern of 4 for odd items, 2 for even items. Calculate both outcomes and interpret them against 95% completion and SUS 65.

**Marking.** 1 → neutral wording (1), task goal (1), ordered actions and decision (2), and authentic repeated evidence before changing persona (1). 2 → access problem and missing feedback (2); text/icon and immediate meaningful feedback (2); demonstrate through keyboard/screen-reader or representative task checks (1). 3 → pilot and fix/retest cycle (1); fixed starting state and success condition (1); define a touch (1); log time (1); label assisted and invalid trials separately (1). 4 → 90% (1); does not reach 95% (1); 3 per adjusted item (1); 30×2.5 = 75 (1); exceeds 65 without implying 75% completion (1).
