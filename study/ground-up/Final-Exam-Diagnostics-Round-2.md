# Final exam diagnostics · Round 2

Five independent practice blocks that fill gaps identified in the [alignment audit](Final-Exam-Alignment.md). Each is worth 20 practice marks. Allow 30 minutes per block, hide the worked answers, and explain each choice in writing. The questions, mark scheme and timing are authored for practice. The current teaching sources guide topic selection.

Mark each step independently. For a missed step, redo it from a blank page after reviewing the matching Foundations and Exam Practice module. Save your score out of 20 and the two skills that cost the most marks.

## Web Technologies · INF13207L

1. **5 marks.** Items are `[{open:true,name:"Lab"},{open:false,name:"Office"},{open:true,name:"Library"}]`. A single click on a nested icon inside a filter button should render the names of open items in order. Describe the array operations, the two names, a way to identify the button from the event, and a safe way to render the names as text.
2. **5 marks.** Store a room filter with the fields `version: 1` and `minCapacity`. The app receives `null`, the malformed string `"{oops"`, or `{"version":1,"minCapacity":"20"}` from local storage. Assume the field must be an integer from 0 to 200. Explain what happens in each case and what the app stores for a valid capacity of 20.
3. **5 marks.** You need to compare counts of booked rooms across buildings. Counts are North 40, South 20, and East unavailable. Choose a chart, explain its baseline, show how you would represent East and give the units and one accessible alternative.
4. **5 marks.** A Vaadin Flow view has a TextField, a Save button and a Grid of rooms. Sketch the success and validation-failure branches of a click handler. Assign responsibilities between the view and service.

<details>
<summary>Worked answers and marks</summary>

1. Filter on `item.open` (1), map each remaining item to `item.name` (1), get Lab and Library in that order (1). For a listener directly on the button, use `event.currentTarget`. For delegation from an ancestor, use `event.target.closest('button')` with suitable scope and null checks (1). Create each list item and set `textContent` (1).
2. Missing key returns null, so use the defaults (1). Catch a JSON parse error and use defaults (1). The third value parses but its capacity is a string, so reject it and fall back (1). For valid input, check record shape, version, integer type and range (1), then store a serialized object such as `JSON.stringify({version: 1, minCapacity: 20})` (1).
3. Bar chart for category counts (1), zero baseline because lengths encode counts (1), mark East as unavailable or leave it out with a note (1), label counts as rooms and use a named building axis (1), provide an equivalent labeled table or text summary (1).
4. Register the server-side listener and read the field value (1). Call a service that enforces business rules and persists the new room (1). On success, refresh or replace the Grid data using its current filter (1) and show success feedback (1). For expected validation failure, preserve input and show an actionable error (1).

</details>

Course materials [Lectures 01–16](https://www.moodle.uevora.pt/2627/course/section.php?id=7500) · [Storage](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=14292) · [Visualisation](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=14293) · [Vaadin](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=14301)

## Software Methods · INF13204L

1. **5 marks.** Draw a UML activity diagram. A user requests equipment. Insufficient stock ends the request. Otherwise a manager reviews it. Approval reserves stock. A rejection requires a reason. Both manager outcomes notify the requester. Show the start/end, decisions, guards and merge.
2. **5 marks.** Two branches edit the same line in a config file. The hotfix is already on `main`. Describe how to merge the feature, resolve the conflict, verify the result, and identify the reproducible release artifact and its source.
3. **5 marks.** A stock service starts with two units. Use JUnit-style assertions to test requesting the last two units and requesting three units. Include fresh setup and checks on resulting state.
4. **5 marks.** A department needs an internal room search now and external equipment requests later. Give one releasable increment and its acceptance check. Describe a feedback loop, one change prompted by feedback, and one configuration item that must be versioned.

<details>
<summary>Worked answers and marks</summary>

1. Initial node followed by request (1). A decision has `[stock insufficient]` and `[stock available]` guards with the insufficient path ending (1). On the available path, branch after manager review (1). Under `[approve]`, reserve stock, and under `[reject]`, record a reason (1). Merge the alternative manager outcomes into notify requester, then end (1). A join would incorrectly wait for both exclusive alternatives.
2. Start from the intended integration branch and merge the feature (1). Compare intent from both edits and resolve/remove markers (1). Stage the resolution, run focused and regression verification, and complete the merge commit (1). Record the resulting commit or release tag and build inputs such as lockfiles and tool versions (1). Identify the built artifact with its version or digest (1).
3. Each test starts with its own service with two available units (1). In the success test, assert acceptance of exactly two (1) and that stock becomes zero (1). In the rejection test, use `assertFalse` or `assertThrows` according to the contract (1) and assert stock remains two (1). For example, with a Boolean API use `assertTrue(service.reserve(2))` and `assertEquals(0, service.available())`.
4. Release working internal room search before equipment requests (1). An acceptance check can query an interval and find only available rooms that meet capacity (1). Have an intended user try the search and record an observed difficulty (1). Change the next increment or acceptance check in response, such as adding a building filter when it blocks a real workflow (1). Version the relevant search contract, acceptance tests or a build dependency lockfile (1).

</details>

Course materials [Theory and practical material](https://www.moodle.uevora.pt/2627/course/section.php?id=6668) · [Git](https://www.moodle.uevora.pt/2627/mod/assign/view.php?id=18865) · [JUnit](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=37635)

## Probability and Statistics · MAT02354L

1. **5 marks.** Three of ten distinct devices are faulty. Draw two devices uniformly without replacement. Give a suitable distribution, the probability of exactly one fault, and the expected number of faults. Explain the dependence between draws.
2. **5 marks.** Arrivals follow a homogeneous Poisson process at two per hour. Find the probability of zero arrivals in 30 minutes. Find the probability that the wait to the next arrival exceeds 45 minutes. Name the count and waiting-time models and keep units explicit.
3. **5 marks.** A simple random sample of 100 observations has a sample proportion of 0.60. Use a large-sample 95% confidence interval with critical value 1.96. State the success/failure-count check, compute the standard error and interval, and interpret the interval.
4. **5 marks.** Five independent people have paired after-minus-before differences of −1, 0, +2, −3, +4. Assume a continuous, approximately symmetric difference distribution around the displacement of interest, with the recorded zero omitted for this exercise. Give the effective sample size, signed ranks and both rank sums. Explain which test uses magnitude ranks and when the direction-only alternative is useful.

<details>
<summary>Worked answers and marks</summary>

1. Hypergeometric with population 10, faulty 3 and draw size 2 (1). Exactly one fault means choose 1 from 3 and 1 from 7 (1) out of choose 2 from 10, giving 21/45 = 7/15 (1). Expected count is 2 × 3/10 = 0.6 (1). The second fault probability is 2/9 after a fault and 3/9 after a good device (1).
2. The count is Poisson with mean 2 × 0.5 = 1 (2). The zero-count probability is exp(−1) ≈ 0.3679 (1). The wait is exponential with hourly rate 2 (1). The probability of exceeding 0.75 hours is exp(−2 × 0.75) ≈ 0.2231 (1).
3. There are 60 successes and 40 failures, supporting the large-sample approximation for this independent random sample (1). The standard error is √(0.60 × 0.40/100) ≈ 0.0490 (1). The margin is 1.96 × 0.0490 ≈ 0.0960 (1). The interval is [0.504, 0.696] (1). The method would cover the fixed true proportion in about 95% of repeated samples under its assumptions (1).
4. Four nonzero pairs (1). Absolute values 1, 2, 3, 4 get ranks 1, 2, 3, 4 with signs −, +, −, + (1). Positive sum is 6 and negative rank magnitude sum is 4 (1). Wilcoxon signed-rank uses the magnitude ranks and the stated symmetry assumption for a location interpretation (1). The paired sign test uses only directions and is an option if a symmetric location model is unsuitable (1).

</details>

Course materials [FUC](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=16389) · [Course exercises and distribution tables](https://www.moodle.uevora.pt/2627/course/view.php?id=1076)

## Data Transformation and Analysis · INF14387L

1. **5 marks.** A housing survey uses only listings from a premium web portal to estimate rents across a city. Define the unit and target population, identify a coverage bias, propose a broader sampling frame and describe one remaining limitation.
2. **5 marks.** Two annotators label the same ten listings for whether they provide verifiable evidence of parking. They agree on seven labels. One says yes for five listings; the other says yes for six. Calculate raw agreement. Specify an evidence field, a pre-agreed missing/ambiguous policy, a way to adjudicate disagreements, and why raw agreement alone can mislead.
3. **5 marks.** For a held-out rent prediction, you have training values of floor area 40, 60 and 80 m² and a test value of 100 m². An illustrative method applies min–max scaling using the training range. Calculate the scaled test value. Explain why it can exceed 1, why combining train and test for fitting is a problem, and how to define a categorical representation for previously unseen cities.
4. **5 marks.** From the corpus `["near school", "near park", "school school"]`, make the count vector for the second document with feature order `near, park, school`. Give the document frequency of `school`, the bigrams in the first and third documents, and one reason to retain a phrase feature.

<details>
<summary>Worked answers and marks</summary>

1. A listing is the observed sampling unit (1). Define the target, such as rental listings for the city and period, or actual leases if the intended claim is about realised rents (1). Premium portal listings may overrepresent higher-priced units or selected neighbourhoods (1). Sample across multiple channels and neighbourhood strata while deduplicating repeated listings (1). Asking rents can differ from signed leases, and some properties remain unlisted or inaccessible (1).
2. Raw agreement is 7/10 = 0.70 (1). Record a verbatim source span or a stable location that supports the label (1). Permit unknown for missing or ambiguous evidence using written guidelines (1). Reconcile disagreements against the source with a reviewer and log why decisions changed (1). Agreement partly reflects prevalence or chance and can hide disagreement on a rare class (1).
3. Training minimum and maximum are 40 and 80 (1). The scaled value is (100−40)/(80−40) = 1.5 (1). A held-out value can be outside the training range (1). Fitting on the combined set uses information from held-out data when estimating transformations (1). Learn categories on training and explicitly define an unknown bucket or a consistent ignore policy (1).
4. The vector is [1, 1, 0] (2). `school` occurs in two documents (1). The bigrams are `near school` and `school school`, respectively (1). A phrase can preserve adjacency, such as distinguishing what a listing says it is near (1).

</details>

Course materials [Acquisition and annotation](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=38282) · [Teaching activities](https://www.moodle.uevora.pt/2627/course/view.php?id=965) · [NLP practice](https://www.moodle.uevora.pt/2627/mod/page/view.php?id=38252) · [Programme scope](https://www.uevora.pt/estudar/estudantes-ue/optativas-livres?curso=2614&uc=INF14387L)

Min–max scaling is programme-extension practice. Prioritize the taught sampling, annotation and text tasks first.

## Human–Computer Interaction · INF13186L

1. **5 marks.** A route app hides saved routes behind an unlabelled icon. The user must remember four route codes from a previous screen. Identify two separate interaction problems, propose a fix for each, and give one observable test criterion.
2. **5 marks.** A team studies student scheduling with a short questionnaire, one observed task and a follow-up interview. State what each method reveals, write one neutral prompt, and explain one limitation of recruiting only project teammates.
3. **5 marks.** You have paper screens and a clickable prototype on a small phone. Give a suitable question for each prototype. Choose an evaluation method for keyboard or switch access, a design change if focus is hard to see, and an observation that would distinguish a discoverability issue from execution difficulty.
4. **5 marks.** Of 24 attempts, 18 are completed independently, three with help, two fail and one is invalid because the browser crashes. Fifteen independent completions took at most three touches. Calculate independent completion and independent completion within three touches among valid attempts. Explain the handling of the crash and two incomplete SUS questionnaires.

<details>
<summary>Worked answers and marks</summary>

1. The icon weakens recognition or discoverability (1). Label it “Saved routes” and keep its location consistent (1). Remembering four codes imposes avoidable working-memory load (1). Show names or a searchable history so choices can be recognized (1). Observe first-attempt success in locating a named saved route from a standard start (1).
2. A questionnaire can measure self-reported patterns (1), an observed task reveals actual sequence and errors (1), and an interview probes reasons or context (1). Ask “How did you decide what to do next?” (1). Teammates have product knowledge and a relationship to the evaluator that can bias results (1).
3. Paper is useful for whether users understand labels or navigation (1). The phone prototype can test actual focus order or interaction feedback (1). Run a representative task without touch using keyboard or switch controls (1). Provide a visible focus indicator that survives relevant display states (1). Note whether the participant can locate the control and then activate it, recording the two stages separately (1).
4. There are 23 usable attempts (1). Independent completion is 18/23 ≈ 78.26% (1). Independent completion within three touches is 15/23 ≈ 65.22% (1). Record the crash and exclusion separately because it prevented observation (1). Report incomplete SUS forms and leave them out of complete-form SUS scoring (1).

</details>

Course materials [Aulas 1–8](https://www.moodle.uevora.pt/2627/course/section.php?id=6497) · [Phase 3 evaluation brief](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=37341)
