# DumbPhone Fraud Assistant with Explainable Transaction Risk Alerts

## Project purpose

The project explores a minimal financial safety interface for a DumbPhone-style environment. Instead of a complex banking dashboard, the user sees a short reason for a suspicious pattern, its supporting transactions, and two actions: review later or dismiss. The implemented artifact is a local browser prototype, separate from any existing personal Android application.

## Problem statement

Financial warnings can be difficult to act on when they omit the reason for an alert or require navigating a complex interface. This prototype demonstrates how transaction features can be translated into concise explanations. Whether this interface improves understanding or response time remains a research question.

## Research questions

1. Can users correctly explain why the assistant raised a transaction alert?
2. How do explanations affect the choice to review or dismiss an alert?
3. What happens when a legitimate shared-recipient pattern triggers a warning?
4. Can equivalent relational and graph representations support the same explanations?

The first three require a future participant study. The fourth is demonstrated only on the bundled synthetic fixture.

## Objectives

- Implement a simple phone-like interface with understandable transaction alerts.
- Show the evidence behind each warning.
- Demonstrate identical features from relational and graph implementations.
- Include a legitimate scenario to expose the limits of simple rules.
- Prepare a reproducible public academic artifact without personal records or credentials.

## Architecture

Synthetic CSV → structured transaction records → SQLite self-join and graph adjacency traversal → equivalent features → rule-based alerts → minimal browser interface → session-local review choices.

SQLite is a relational database. The graph component is an in-memory directed multigraph implemented with Python collections; it is not Neo4j or another graph database. The browser is a simulation, not an installed Android application.

## Detection logic

For each owner transaction at time t, count distinct sender accounts paying the same recipient in the inclusive interval [t − 30 minutes, t]. Three or more senders trigger a review reason. A recipient is new when the owner has no earlier transfer to it in the fixture; a new recipient and an amount of at least BDT 5,000 trigger a second reason. One reason produces “Review”; two produce “High”. Neither category establishes fraud.

Only records at or before the transaction time contribute to its features. The fixture uses unique timestamps; records with equal timestamps are treated as simultaneous. Newness is relative to the limited available history. Amounts are integer BDT in this small fixture; a production implementation should use currency minor units.

## Implemented observations

The fixture contains twelve transfers, of which eight are sent by OWNER. Both implementations return identical feature dictionaries. T07 has three incoming senders in its window and is a first payment of BDT 9,000, so it receives two reasons. T10 has three incoming senders and an amount of BDT 1,800, so it receives one reason. Its legitimate household annotation exposes a false positive. The annotation is excluded from feature extraction and alert decisions.

This is a functional scenario demonstration. The annotations are authored examples rather than independently established fraud labels. No predictive accuracy, user-study outcomes or performance advantage is claimed.

## Proposed evaluation

For a future classroom usability study, compare the same simulated alerts with and without explanations. Counterbalance condition order across consenting participants. Ask each participant to explain the warning and select an action on several suspicious and legitimate scenarios. Predefine expected interpretations and acceptable actions before the sessions.

Measure explanation comprehension, response time, review choices and perceived clarity. Report sample size, recruitment method, task materials and uncertainty. Avoid collecting bank details or real financial messages. No such study has been completed for the current artifact.

For larger technical evaluation, use a suitable labelled dataset, chronological splits and equivalent features in both implementations. Compare precision, recall, false-positive rate and PR-AUC only when independent labels are available. Measure database latency under controlled conditions separately from interface usability.

## Limitations

- Only twelve handcrafted records and fixed thresholds.
- No SMS ingestion, Android integration or real-time banking connection.
- Multi-account patterns require a data source beyond one phone's own messages.
- No machine learning, probability estimates or confirmed fraud detection.
- No persistent review storage or participant evaluation.
- No evidence that graph storage outperforms relational storage.

## Final report

The seven-page report is in report/DumbPhone_CSE311_Project_Report.pdf. It follows the supplied CSE311 sample's evaluation sheet and report format. Mohima Sharmin's student name and ID, 221-15-5855, were retrieved from the supplied Paper Correction project. The sample's course teacher, semester and section fields are retained. Academic reference metadata was checked through Crossref. The actual demo scope and proposed evaluation are distinguished throughout the report.

