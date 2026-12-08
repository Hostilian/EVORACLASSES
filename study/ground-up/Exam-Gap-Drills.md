# Five drills for gaps in the Ground Up deck

These are original study exercises based on course material. Try the problem before opening its worked answer.

## 1. Statistics — choose and interpret a test from output

A hypothetical independent random sample compares average weekly study time in two student groups. Group A has 24 observations with mean 12.4 hours and standard deviation 5.0. Group B has 36 observations with mean 10.0 hours and standard deviation 2.7. Within-group Q–Q plots look approximately straight and show no large outliers. Define the difference as Group A minus Group B.

| Output | Assumption or test | p-value | 95% confidence interval for A − B |
|---|---|---:|---|
| Variance check | Levene | 0.005 | — |
| Row 1 | Equal-variance two-sample t | 0.019 | [0.40, 4.40] hours |
| Row 2 | Welch two-sample t | 0.039 | [0.13, 4.67] hours |

At the 5% level, state the null and alternative, choose a row, justify the choice using the given assumptions, and explain the result and interval in context. Then plan a separate two-sided 95% proportion estimate with a target margin of error of 0.05 and no prior proportion estimate.

<details>
<summary>Worked answer</summary>

- Use H₀: μA − μB = 0 and H₁: μA − μB ≠ 0. The independent random observations and plots support the mean comparison. Levene's p = 0.005 gives evidence of unequal variances, so use the Welch row.
- With p = 0.039, reject H₀ at 5%. The sample supports a positive mean difference. The 95% interval runs from 0.13 to 4.67 hours for μA − μB. The data support an association with group membership under this design.
- For a large-sample simple-random-sampling plan, use the conservative value p = 0.5. Round up \(1.96^2(0.5)(0.5)/0.05^2 = 384.16\) to **385** observations.

</details>

Source basis: [Statistics FUC](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=16389) · [lecturer's illustrative examples from other units](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=36975).

## 2. Data — sample and annotate listings before extraction

You are building a dataset of rental adverts from three cities. One site has mostly recent city-centre listings. A record reads “850 euros” with no interval. Define the intended population, a sampling plan, the annotation for this field and two quality checks.

<details>
<summary>Worked answer</summary>

- Define the geography, date window, types of lease and platforms covered by the acquisition. Sample across the three cities, dates and multiple permitted sources. Report what cannot be observed, including listings that never appear on those sites.
- Keep amount = 850 and currency = EUR for the example. Set payment period to unknown unless the source text or structured metadata supports it. Keep the evidence span and source identifier.
- Check duplicate and syndicated listings before counting observations. Have two annotators independently label a subset, compare agreement on ambiguous periods, and document a revised rule and adjudication.

</details>

Source basis: [lecturer's F1 topic notice on acquisition, annotation and quality](https://www.moodle.uevora.pt/2627/mod/forum/discuss.php?d=4168).

## 3. Software Methods — write and explain the boundary test

A booking accepts capacities from 1 to 50. For this exercise, the constructor `new Booking(capacity)` throws `IllegalArgumentException` outside that range and `capacity()` returns the stored value. Write a JUnit 5 test for each edge and explain which inputs make it a boundary test.

<details>
<summary>Worked answer</summary>

```java
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;

class BookingTest {
    @Test
    void acceptsLowerBoundary() {
        assertEquals(1, new Booking(1).capacity());
    }

    @Test
    void acceptsUpperBoundary() {
        assertEquals(50, new Booking(50).capacity());
    }

    @Test
    void rejectsBelowLowerBoundary() {
        assertThrows(IllegalArgumentException.class, () -> new Booking(0));
    }

    @Test
    void rejectsAboveUpperBoundary() {
        assertThrows(IllegalArgumentException.class, () -> new Booking(51));
    }
}
```

The inputs pair the lowest and highest valid capacities with their nearest invalid neighbours. This checks inclusive boundaries and gives clear failure names.

</details>

Source basis: [testing lecture](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=37636) · [JUnit lecture](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=37635).

## 4. HCI — evaluate the interface and prioritise fixes

A booking prototype shows validation errors only with a red border. Entering a date that has already passed locks the form until the page is reloaded. Propose a short heuristic inspection. Report both issues with severity arguments and describe a follow-up user test.

<details>
<summary>Worked answer</summary>

- Give multiple evaluators the same task and severity rubric. Have them inspect independently, record findings against specific interface states, then merge duplicates and agree priorities. Ask about frequency, impact and ease of recovery.
- The expired date lockout blocks task completion and may discard other input, so it has high impact. Validate inline, keep the form usable and preserve other values.
- A colour-only indication can hide the problem for some users. Add specific error text linked to the field, support focus and keyboard navigation, and test that the problem is conveyed by a screen reader. Severity depends on whether the user can detect and correct the error at all.
- In the follow-up, give participants a scenario involving an invalid date and measure whether they identify the error and recover without losing their other entries.

</details>

Source basis: [screen design and prototyping](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=37931) · [user and heuristic evaluation](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=37932).

## 5. Web — implement and trace browser-side storage

Write a small browser-side function that reads a recent-search list from `localStorage`. A missing value, malformed JSON or a value of the wrong type should result in an empty list. Then provide a function to add the latest query, remove an exact duplicate and cap the list at three.

<details>
<summary>Worked answer</summary>

```javascript
const key = "recent-searches";

function readRecentSearches() {
  try {
    const raw = localStorage.getItem(key);
    const items = raw === null ? [] : JSON.parse(raw);
    return Array.isArray(items) && items.every(item => typeof item === "string")
      ? items : [];
  } catch {
    return [];
  }
}

function rememberSearch(query) {
  const recent = readRecentSearches().filter(saved => saved !== query);
  const next = [query, ...recent].slice(0, 3);
  localStorage.setItem(key, JSON.stringify(next));
  return next;
}
```

Trace from `["maps","rooms","data"]` with query `"rooms"`. You should get `["rooms","maps","data"]`. In a production UI, handle storage write errors and keep private data out of persistent search history.

</details>

Source basis: [Web lecture sequence, client-side storage](https://www.moodle.uevora.pt/2627/course/section.php?id=7500).
