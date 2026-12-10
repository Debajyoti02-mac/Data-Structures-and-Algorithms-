# DSA Journey

```text
┌───────────────────────────────────────────────┐
│                                               │
│             D S A   J O U R N E Y             │
│                                               │
│        LEARN  ->  IMPLEMENT  ->  ANALYZE       │
│                                               │
└───────────────────────────────────────────────┘
```

![Python](https://img.shields.io/badge/PYTHON-000000?style=for-the-badge&logo=python&logoColor=00FF88)
![DSA](https://img.shields.io/badge/DSA_PRACTICE-000000?style=for-the-badge&logo=leetcode&logoColor=FFA116)
![GitHub](https://img.shields.io/badge/GIT%20%2F%20GITHUB-000000?style=for-the-badge&logo=github&logoColor=00FF88)
![Status](https://img.shields.io/badge/STATUS-ACTIVE-000000?style=for-the-badge&labelColor=000000&color=00FF88)

```text
┌─ SYSTEM STATUS ─────────────────────────────────
│  LANGUAGE : Python
│  MODE     : Learn -> Implement -> Analyze
│  ROUTINE  : 3 problems per study day
│  PROGRESS : Problem 171 completed
│  SOLUTIONS: 187 Python files across 15 topic folders
│  STATUS   : ● ACTIVE
└─────────────────────────────────────────────────
```

**Theme:** Black terminal aesthetic with monospace panels, black badges, and green accents. GitHub controls the actual page background through the viewer's theme.

---

## `01 / ABOUT`

A daily practice repository for building strong **Data Structures and Algorithms (DSA)** fundamentals using Python.

The objective is not simply to increase the solved count. It is to understand the logic, debug mistakes, recognize patterns, analyze complexity, and solve unfamiliar problems independently.

```text
$ objective
> Build reasoning, not memorized code.
```

## `02 / OBJECTIVES`

| ID | Objective |
|---|---|
| `[01]` | Strengthen problem-solving fundamentals |
| `[02]` | Understand time and space complexity |
| `[03]` | Implement data structures from scratch |
| `[04]` | Recognize patterns and choose suitable approaches |
| `[05]` | Test edge cases and debug mistakes |
| `[06]` | Maintain a consistent GitHub contribution history |
| `[07]` | Improve independent problem-solving |
| `[08]` | Learn algorithms through implementation and revision |

## `03 / TECH STACK`

```text
LANGUAGE         Python (>= 3.14, managed with uv)
PRACTICE         DSA problems / LeetCode-style exercises
SIDE NOTES       Rust basics (main.rs)
VERSION CONTROL  Git
REMOTE           GitHub
```

## `04 / LEARNING PATH`

```mermaid
%%{init: {'theme': 'dark', 'themeVariables': {'primaryColor': '#101010', 'primaryTextColor': '#00ff88', 'primaryBorderColor': '#00ff88', 'lineColor': '#00ff88', 'secondaryColor': '#151515', 'tertiaryColor': '#080808', 'fontFamily': 'monospace'}}}%%
flowchart TD
    A["Arrays"] --> B["Strings"]
    B --> C["Hash Maps"]
    C --> D["Two Pointers"]
    D --> E["Sliding Window"]
    E --> P["Prefix & Suffix"]
    P --> F["Sorting"]
    F --> G["Binary Search"]
    G --> H["Stack & Queue"]
    H --> I["Linked Lists"]
    I --> J["Trees & BST"]
    J --> K["Graphs"]
    K --> L["Recursion & Backtracking"]
    L --> M["Greedy"]
    M --> N["Dynamic Programming"]

    classDef practiced fill:#101010,stroke:#00ff88,color:#00ff88,stroke-width:2px
    classDef learning fill:#151515,stroke:#f0ad4e,color:#f0ad4e,stroke-width:2px
    classDef upcoming fill:#080808,stroke:#555,color:#aaa

    class A,B,C,D,E,P,F,G practiced
    class H learning
    class I,J,K,L,M,N upcoming
```

### Topic Progress

| Topic | Status | Focus | Folder |
|---|---|---|---|
| Arrays | `PRACTICED` | Runs, subarrays, second-largest, move zeroes | `array/`, `advance array/` |
| Strings | `PRACTICED` | Frequency, palindromes, longest substring | `String/` |
| Hash Maps | `PRACTICED` | Frequency counting, lookup, Two Sum | `mixing hash/` |
| Two Pointers | `PRACTICED` | 3Sum, container with most water, rain water | `Two pointer/` |
| Sliding Window | `PRACTICED` | Fixed and variable-size windows | `sliding_window/` |
| Prefix & Suffix | `PRACTICED` | Running sum, pivot index, product except self | `Prefix & Suffix/` |
| Sorting | `PRACTICED` | Bubble, Selection, Insertion, merging sorted arrays | `sorting/` |
| Binary Search | `PRACTICED` | Rotated arrays, peak element, first/last position | `Binary search/`, `Practice Binary search/` |
| Stack & Queue | `LEARNING` | Min stack, valid parentheses | `Stack/` |
| Linked Lists | `UPCOMING` | Nodes, traversal, operations | - |
| Trees & BST | `UPCOMING` | Traversal and tree operations | - |
| Graphs | `UPCOMING` | Traversal and graph algorithms | - |
| Recursion & Backtracking | `UPCOMING` | Recursive problem-solving | - |
| Greedy | `UPCOMING` | Local optimal choices | - |
| Dynamic Programming | `UPCOMING` | Overlapping subproblems | - |

*Revision folders (`Practice problem/`, `practice folder/`, `practice of all.py/`, `EXTRA Problem solving ability/`) mix problems from several topics for review.*

## `05 / DAILY LOG`

Each study day follows a structured routine:

- 2 problems from the current topic.
- 1 revision problem from a previously covered topic.
- Problems are attempted one at a time.
- Solutions are reviewed for correctness and complexity.

| Date | Problems | Topics / Notes |
|---|---:|---|
| 2026-10-18 | 7 | Strings, sets, frequency maps, unique/repeated characters, Sliding Window |
| 2026-11-04 | 3 | Insertion Sort, Merge Two Sorted Arrays, Valid Anagram |
| 2026-11-05 | 3 | Minimum Size Subarray Sum, Longest Subarray with Sum at Most K, Bubble Sort revision |

### Latest Logged Session: 2026-11-05

```text
┌─ SESSION REPORT ─────────────────────────────────
│  PROBLEM 169 : Minimum Size Subarray Sum
│  TOPIC       : Sliding Window
│  RESULT      : SOLVED WITH GUIDANCE
│
│  PROBLEM 170 : Longest Subarray with Sum at Most K
│  TOPIC       : Sliding Window
│  RESULT      : SOLVED WITH GUIDANCE
│
│  PROBLEM 171 : Bubble Sort
│  TOPIC       : Sorting
│  RESULT      : SOLVED INDEPENDENTLY
│
│  COMPLETION  : 3 / 3
└─────────────────────────────────────────────────
```

*Session counts include problems completed with guidance. Problem numbers represent this repository's practice sequence, not necessarily official LeetCode submission counts.*

## `06 / REPOSITORY STRUCTURE`

```text
Data-Structures-and-Algorithms-/
│
├── array/                          20   array patterns and runs
├── advance array/                   3   harder array problems
├── String/                         31   frequency, palindromes, substrings
├── mixing hash/                     8   hash map problems
├── Two pointer/                    13   pair, triplet, and window problems
├── sliding_window/                 12   fixed and variable windows
├── Prefix & Suffix/                 7   running sums, product except self
├── sorting/                         8   bubble, selection, insertion, merge
├── Binary search/                  12   core binary search problems
├── Practice Binary search/         10   binary search revision
├── Stack/                           3   min stack, valid parentheses
│
├── Practice problem/               31   mixed revision
├── practice folder/                 8   mixed revision
├── practice of all.py/              7   mixed revision
├── EXTRA Problem solving ability/  14   extra challenge problems
│
├── main.rs                              Rust basics practice
├── pyproject.toml / uv.lock             Python project config (uv)
└── README.md
```

## `07 / WORKFLOW`

```text
[01] UNDERSTAND THE PROBLEM
          |
          v
[02] IDENTIFY AN APPROACH
          |
          v
[03] IMPLEMENT IN PYTHON
          |
          v
[04] TEST EDGE CASES
          |
          v
[05] ANALYZE TIME & SPACE
          |
          v
[06] REVIEW AND DEBUG
          |
          v
[07] COMMIT & PUSH
          |
          └──────────────> NEXT PROBLEM
```

## `08 / DAILY RULES`

```text
[01] Exactly 3 problems per study day.
[02] 2 problems from the current topic.
[03] 1 problem from a previous topic.
[04] Solve one problem at a time.
[05] Attempt independently before requesting hints.
[06] Review mistakes and complexity.
[07] Stop after completing the third problem.
```

## `09 / PRINCIPLES`

```text
[+] Consistency over intensity
[+] Understand before memorizing
[+] Debug mistakes instead of hiding them
[+] Prefer clear logic over unnecessary complexity
[+] Learn independently, one problem at a time
[+] Use hints to develop reasoning, not skip it
[+] Focus on problem-solving, not just solved counts
```

## `10 / RUN A SOLUTION`

```bash
python "String/Valid Palindrome.py"
```

## `11 / GIT WORKFLOW`

```bash
git add .
git commit -m "solve: describe the problem"
git push origin main
```

Example:

```bash
git add .
git commit -m "solve: valid parentheses"
git push origin main
```

## `12 / CURRENT MISSION`

```text
┌─ MISSION ───────────────────────────────────────
│
│  Become confident at solving DSA problems
│  independently.
│
│  CURRENT POSITION
│  Problem 171 completed.
│  Binary Search practiced; Stack started.
│
│  CURRENT FOCUS
│  Stack & Queue, with revision of Sliding Window,
│  Sorting, and Binary Search.
│
│  NEXT MILESTONE
│  Finish Stack & Queue, then move into
│  Linked Lists.
│
│  RULE
│  Every problem improves reasoning, not just
│  the solved count.
│
└─────────────────────────────────────────────────
```

```text
$ exit
[ SESSION ACTIVE ]
```
