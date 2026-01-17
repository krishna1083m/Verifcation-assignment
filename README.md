Absolutely 👍
Here is the **UPDATED, HUMANIZED, READY-TO-PASTE `README.md`**, with a **clear explanation about manual input of URLs and file paths**, added naturally and professionally.

You can **copy–paste this directly** into your `README.md`.

---

# *Verification Assignment – Tasks 1, 2 & 3*

This repository contains my solution for the verification assignment, implemented as **three independent verifiers**, one for each task.

Each verifier follows the same core idea:

> **Extract data → validate conditions → return a clear result with evidence**

---

##  Project Structure

```
project-root/
│
├── verifiers/
│   ├── url_verifier.py          # Task-1: URL verification
│   ├── dom_verifier_live.py     # Task-2: Live DOM verification (Playwright)
│   └── dom_verifier_html.py     # Task-3: Offline HTML verification (BeautifulSoup)
│
├── snapshots/
│   ├── snapshot_listing.html
│   └── snapshot_listing_fail.html
│
├── requirements.txt
└── README.md

```

---

##  Task-1: URL Verifier

### What this does
Validates whether a GitHub search URL satisfies the required query constraints.

### Constraints checked
- `repo:microsoft/playwright`
- `is:issue`
- `is:open`
- `label:bug`
- `type=issues`

### How to run
```bash
python verifiers/1_url_verifier.py
````

You will be prompted to **manually enter the URL**.
This allows different test URLs to be verified without changing the code.

### Assumptions made

* The URL may be URL-encoded
* Order of query parameters does not matter
* Extra query parameters are allowed
* All required tokens must be present

### How it works

* The URL is parsed using the Python standard library
* Search tokens are extracted and stored in a `set`
* Validation is done using set difference
* Evidence is extracted dynamically from the URL

### Output 

```json
{
  "success": true,
  "reason": "URL query contains all required search constraints",
  "evidence": {
    "repo": "microsoft/playwright",
    "type": "issues",
    "tokensFound": [
      "repo:microsoft/playwright",
      "is:issue",
      "is:open",
      "label:bug"
    ]
  }
}
```

---

##  Task-2: Live DOM Verifier

### What this does

Verifies a **live Wikipedia page** by inspecting the **rendered DOM** using a real browser.

### Page verified

```
https://en.wikipedia.org/wiki/Taj_Mahal
```

### Conditions checked

1. Page title contains **“Taj Mahal”**
2. Infobox **Location** contains **“Agra”**

### How to run

```bash
pip install playwright
playwright install
python verifiers/2_dom_verifier_live.py
```

You will be prompted to **manually enter the page URL**.
This makes it easy to test both valid and invalid pages without modifying the code.

### Assumptions made

* The page is publicly accessible
* Wikipedia uses a standard infobox structure
* Partial and case-insensitive matches are acceptable
* A browser context is required for reliable DOM access

### Selectors used (and why)

* `table.infobox` → identifies structured metadata
* `tr`, `th`, `td` → traditional row-by-row traversal
* Header text `"Location"` → semantic matching instead of fragile selectors

### Output 

```json
{
  "success": true,
  "reason": "Page title and location verified successfully",
  "evidence": {
    "pageTitle": "Taj Mahal - Wikipedia",
    "location": "Agra, Uttar Pradesh, India"
  }
}
```

---

## Task-3: Offline HTML Verifier 

### What this does

Verifies constraints from a **static HTML snapshot** without using the internet or a browser.

### Constraints checked

* `price ≤ 3000`
* `city == Pune`
* `bedrooms == 2`

### How to run

```bash
pip install beautifulsoup4
python verifiers/3_dom_verifier_html.py
```

You will be prompted to **manually enter the HTML file path**.
This avoids hard-coding paths and allows the verifier to work on any snapshot file.

### Assumptions made

* The HTML uses `data-*` attributes
* The snapshot is well-formed HTML
* No JavaScript execution is required
* Attribute values can be safely converted to integers

### Selectors used (and why)

* `[data-price]` → price extraction
* `[data-city]` → city extraction
* `[data-bedrooms]` → bedroom count

`data-*` attributes were chosen because they are stable, explicit, and independent of page layout.

### Output 

**PASS**

```json
{
  "success": true,
  "reason": "All constraints satisfied",
  "evidence": {
    "price": 2800,
    "city": "Pune",
    "bedrooms": 2
  }
}
```

**FAIL**

```json
{
  "success": false,
  "reason": "One or more constraints failed",
  "evidence": {
    "price": 4500,
    "city": "Mumbai",
    "bedrooms": 3,
    "violations": ["price", "city", "bedrooms"]
  }
}
```

---

##  Evidence

**URL Verifier**
![img_2.png](output/img_2.png)


**DOM Verifier live**
![img_1.png](output/img_1.png)


**DOM Verifier html**
![img_3.png](output/img_3.png)

---

##  Test Case Results

| Task   | Pass Case | Fail Case |
| ------ | --------- | --------- |
| Task-1 | ✅         | ✅         |
| Task-2 | ✅         | ✅         |
| Task-3 | ✅         | ✅         |

All test cases behave as expected.

---

##  Dependencies

```
playwright
beautifulsoup4
```

(Standard Python libraries are not listed.)

---

##  *Final Notes*

* Manual input of URLs and file paths is intentional and allows flexible testing
* Each task is independent and self-contained

---

Thank you for reviewing this submission.

```
