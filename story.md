# Story of Building an Enterprise-Level BDD UI Automation Framework (Python + Behave + Playwright)

## Introduction

This document explains the journey of building a Behavior-Driven UI automation framework step by step, starting from a simple structure and gradually improving it into an enterprise-level automation framework similar to what is used in real projects in medical, enterprise, and large-scale software systems.

The goal of this project was not only to make tests run, but to understand:

* How real automation frameworks are designed
* Why certain folder structures exist
* Why hooks, config files, and runners are needed
* How enterprise projects manage large automation suites
* What problems occur while building such frameworks
* How senior QA engineers think while designing automation

This story explains the evolution of the framework from the beginning until we reached a structure that supports:

* Behave BDD execution
* Playwright browser automation
* JSON data injection
* Hooks using environment.py
* Tag-based execution
* Config and credential management
* Page Object Model
* Actions layer
* Utils layer
* Custom execution order
* main.py runner
* Enterprise-style architecture

---

## Phase 1 — Understanding the Existing Framework

The starting point of this journey was an existing automation project that already had a structure like:

```
features/
steps/
environment.py
input-files/
CommonSteps.py
NavigationHelpers.py
behave.ini
ExecutionOrder.py
main.py
```

At first, this structure looked confusing, because:

* There was no clear Page Object Model
* Helpers were used instead of pages
* JSON files were stored in input-files
* Credentials were stored in Windows Credential Manager
* Tests were run using behave, but also using ExecutionOrder.py
* Reports were generated using formatter and Allure

The goal became:

> Recreate a similar framework from scratch to understand why it was designed this way.

---

## Phase 2 — Creating the Basic Project Structure

We started by creating a clean project and basic folders.

```
BDD_Enterprise_QA_python_behave_2026/

features/
features/steps/
input-files/
reports/
environment.py
behave.ini
```

At this stage the goal was simple:

* Make behave run
* Open browser using Playwright
* Execute one feature file

We created:

* Login.feature
* LoginSteps.py
* environment.py
* behave.ini

This was the first working state.

---

## Phase 3 — Setting Up Virtual Environment and Dependencies

During setup we faced real-world issues:

* greenlet build error
* Visual C++ build tools missing
* version conflicts

We learned that enterprise projects often require:

```
virtual environment
requirements.txt
fixed versions
```

We decided to use:

```
pip install behave
pip install playwright
pip install keyring
pip install allure-behave
```

This phase showed that environment setup itself is a big part of automation work.

---

## Phase 4 — Understanding environment.py Hooks

We created environment.py with hooks:

```
before_all
before_scenario
after_step
after_scenario
after_all
```

We learned why hooks exist:

* start browser once
* create new page per scenario
* load JSON data
* take screenshot on failure
* close browser at end

We also saw real errors:

* context.browser not found
* hook not executed
* wrong file path

Fixing these helped understand how behave actually works internally.

---

## Phase 5 — Adding JSON Data Injection

Instead of hardcoding data in feature files, we created:

```
input-files/test-data.json
```

We loaded it in:

```
before_all
context.testdata
```

This allowed steps to use:

```
context.testdata["valid_user"]
```

We learned why enterprise frameworks prefer JSON:

* reusable
* environment-based
* scalable
* secure
* easier to maintain

We also fixed real errors:

```
TypeError: list indices must be integers
FileNotFoundError
wrong path
```

This matched real debugging situations in projects.

---

## Phase 6 — Using Scenario Outline vs JSON

We compared two approaches:

Scenario Outline:

```
Examples table
```

JSON:

```
external data file
```

We learned:

| Use case    | Best method    |
| ----------- | -------------- |
| small data  | Examples       |
| large data  | JSON           |
| secure data | JSON           |
| enterprise  | JSON + Outline |

We updated features to use:

```
Scenario Outline + JSON key
```

This is common in real automation frameworks.

---

## Phase 7 — Avoiding Duplicate Steps (AmbiguousStep Error)

We got errors like:

```
AmbiguousStep
step already defined
```

This happened because multiple step files had same step.

We created:

```
CommonSteps.py
```

Shared steps moved there.

We learned the rule:

```
Shared steps → CommonSteps
Feature steps → FeatureSteps
```

This matched the existing framework structure.

---

## Phase 8 — Using Tags for Execution Control

We added tags:

```
@component
@product
@sanity
@regression
@pom
```

We learned why tags are important:

* run only some tests
* run smoke tests
* run regression
* run product tests
* run in CI

We used:

```
behave --tags=@component
```

This matched real project usage.

---

## Phase 9 — Improving behave.ini and Reports

We configured:

```
pretty format
HTML formatter
Allure formatter
```

We faced real issues:

```
DuplicateOptionError
BAD_FORMAT
allure not recognized
PATH not set
```

We learned that many automation problems are environment problems, not code problems.

This is common in enterprise work.

---

## Phase 10 — Creating Page Object Model (POM)

The existing framework did not use POM, but we created it to understand modern design.

We added:

```
pages/login_page.py
```

Steps started calling page methods instead of locators.

We learned:

```
Feature → Step → Page → Playwright
```

This makes code cleaner.

---

## Phase 11 — Adding Actions Layer

We added:

```
actions/login_actions.py
```

New flow:

```
Feature → Step → Actions → Page → Playwright
```

Why actions layer?

* business logic separation
* reusable flows
* cleaner steps

This is used in large frameworks.

---

## Phase 12 — Creating Utils Layer

We created:

```
utils/config.py
utils/credential_manager.py
utils/file_reader.py
```

We moved:

* URLs → config.json
* credentials → keyring
* file reading → utils

This matched real enterprise projects where nothing is hardcoded.

---

## Phase 13 — Creating ExecutionOrder.py

We created custom runner:

```
ExecutionOrder.py
```

Why?

Because behave runs alphabetically, but real projects need order.

Example:

```
setup → login → tests → cleanup
```

ExecutionOrder.py runs features in required order.

This matched the existing project.

---

## Phase 14 — Creating main.py Runner

We created:

```
main.py
```

This allowed:

```
python main.py
python main.py component
python main.py full
```

This is used in CI pipelines.

Real projects often run tests using main.py, not behave directly.

---

## Phase 15 — Learning How to Understand Existing Frameworks

We learned a method:

1. Read README
2. Check behave.ini
3. Check environment.py
4. Check feature files
5. Check steps
6. Check helpers
7. Check input-files
8. Run tests
9. Add prints
10. Trace flow

This is how senior engineers understand unknown projects.

---

## Phase 16 — Learning Debugging Skills

We debugged many real issues:

* AmbiguousStep
* Hook error
* JSON error
* Path error
* Allure error
* behave.ini error
* locator error

This showed that debugging is a major part of automation work.

---

## Phase 17 — Final Framework Structure

Final structure became:

```
features/
steps/

pages/
actions/
utils/

input-files/
reports/

environment.py
behave.ini
ExecutionOrder.py
main.py
```

This is very close to real enterprise frameworks.

---

## Conclusion

This project was not just about writing tests.

It was about understanding:

* why frameworks are designed this way
* how enterprise automation works
* how to debug complex projects
* how to design scalable structure
* how to read existing code
* how to think like a senior QA engineer

This journey shows that building an automation framework is not only coding,
it is architecture, debugging, design, and understanding real-world problems.
