# Emergency-Resource-Dispatch-Analyzer

## Project Description

This project analyzes resource requests received during a disaster drill.
Each request is categorized based on demand level and filtered using a personalized logic rule (PLI).
The final dispatch report shows valid, invalid, and filtered requests.

---
## Problem Statement

The program:
* Accepts runtime input for resource requests
* Categorizes requests into:
  * Invalid (< 0)
  * Low Demand (1–20)
  * Moderate Demand (21–50)
  * High Demand (> 50)
* Counts total valid requests
* Applies a Personalized Logic Implementation (PLI) rule
* Generates a final dispatch report

---
## Logic Used

1. Take number of requests as input.
2. Store all requests in a list.
3. Use a `for` loop to categorize each request.
4. Count valid requests.
5. Calculate:

   * **L = Length of name (excluding spaces)**
   * **PLI = L % 3**
6. Apply filtering rule based on PLI value.
7. Display final categorized lists.

---
## How to Run

1. Open terminal or IDE.
2. Run the Python file:

```
Emergency-Resource-Dispatch-Analyzer.py
```

3. Enter inputs when prompted.

---

## Learning Outcome

* Implemented classification logic using loops and conditionals
* Applied modulo-based personalization logic
* Improved structured problem-solving skills
* Practiced clean output formatting
