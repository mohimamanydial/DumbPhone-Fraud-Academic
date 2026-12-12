# Explainable Fraud Risk Alerts for a DumbPhone

Mohima Sharmin | Student ID 221-15-5855

## Abstract
A minimal DumbPhone interface can present financial warnings without requiring a complex banking dashboard. This project implements an explainable financial safety assistant as a local browser prototype. Twelve fictional transfers are processed through SQLite relational queries and an in-memory directed multigraph. Both methods extract the same two features: distinct senders paying a recipient within 30 minutes and recipient newness in the available owner history. Fixed rules produce short explanations, supporting transaction evidence and review or dismiss actions. The implementations agree on all eight owner transfers. T07 receives two risk reasons, while T10 receives one despite representing a legitimate household payment. This false positive shows why an alert should request review rather than declare fraud. The prototype uses no external APIs, credentials or personal financial records. The results demonstrate reproducible functionality on synthetic scenarios; detection accuracy, database performance and user comprehension remain unmeasured.


## 1. Introduction

Financial transaction warnings need to help the user understand what to check. A recipient receiving funds from several accounts can be a suspicious collection point, but the same structure can also describe a legitimate household payment. The purpose of this project is to expose the evidence behind such a warning in a small, readable interface.

The DumbPhone idea motivates a screen with one financial task at a time. Each alert shows the transfer amount, recipient, reasons and supporting relationships. The owner can mark it for review or dismiss it. The prototype is a browser simulation, so it does not claim native Android integration or access to bank accounts.

The database question is whether equivalent relational and graph representations can support the same explanations. SQLite performs a self-join over transfers; a separate Python graph implementation traverses incoming edges. The project compares their computed features, while reserving speed, predictive accuracy and usability comparisons for future evaluation.


## 2. Related Work


## 2.1 Graph Relationships and Anomaly Detection

Akoglu, Tong and Koutra survey graph-based anomaly detection and discuss how relationships provide evidence beyond isolated records [1]. This motivates representing accounts as nodes and transfers as directed edges. Our prototype uses a simple shared-recipient rule rather than a learned graph anomaly model.


## 2.2 Explanations and User Decisions

Miller reviews explanations from the social sciences and argues for attention to the person receiving an explanation [2]. Ribeiro, Singh and Guestrin demonstrate the importance of explaining individual model predictions [3]. Their work concerns broader explanation methods; our rule-based interface instead displays the exact facts that triggered each warning.

A visible explanation does not by itself establish better decisions. Whether users understand the shared-recipient warning, distinguish risk from proof, and respond appropriately must be evaluated through tasks with consenting participants. The current prototype demonstrates these interface elements without claiming measured usability benefits.


## 2.3 Relational Features and Evaluation

SQLite supports joins, grouping and indexes that can calculate relationship features directly [5]. A graph representation therefore should not be compared with a relational baseline that is denied the same information. Both implementations in this project use identical transactions, time windows and thresholds.

Saito and Rehmsmeier explain the usefulness of precision-recall analysis on imbalanced classification datasets [4]. If this project later uses independent fraud labels, precision, recall, PR-AUC and false-positive rate can assess detection. Those measures are not estimated from the twelve handcrafted demonstration records.


## 3. Methodology


## 3.1 Architecture and Transaction Schema

The local system loads transactions.csv into typed records. The SQLite relation transfers has id as its primary key, with minute, sender, recipient and amount_bdt fields. An index on recipient and minute supports the time-window join. The graph keeps the same transfers as timestamped edges indexed by recipient node. Scenario annotations remain outside both feature extractors.

Only the user-facing review choices use browser session storage. Refreshing the page preserves a choice in that tab; reset removes it. The Python server binds to 127.0.0.1 and exposes only the page and analysis endpoint. No payment is initiated, cancelled or blocked.


## 3.2 Detection Rules and Scenario Setup

For each owner transfer at minute t, the system counts distinct senders paying the same recipient in the inclusive interval [t - 30, t]. Three or more senders produce a shared-recipient reason. A second reason is produced when the owner has no earlier transfer to that recipient and the current amount is at least BDT 5,000. One reason produces Review; two produce High. These are demonstration categories, not probabilities.

The fixture contains twelve transfers at unique timestamps, including eight owner transfers. T07 is a planted suspicious collection: ACCOUNT_A, ACCOUNT_B and OWNER pay NEW_RECIPIENT within ten minutes, and OWNER sends BDT 9,000. T10 is a legitimate household collection: three accounts pay HOUSEHOLD within ten minutes, with an owner amount of BDT 1,800.

Feature extraction excludes future transfers. Recipient newness is relative to the fixture history; thresholds are illustrative and amounts use whole BDT integers.


## 3.3 Functional Verification and Evaluation Scope

A deterministic verification checked the record count, owner count, SQL-graph feature equality and the exact two alert outputs. The local HTTP page and JSON analysis endpoint were also retrieved successfully. This verifies the core data path. No classroom participant sessions or database latency trials were conducted.


## 4. Results and Discussion


## 4.1 Synthetic Scenario Outcomes

Table 1 lists the complete owner-side outputs. Sender counts include the current transaction and other transfers within the preceding window. Familiar recipients do not trigger the new-recipient amount rule. The six routine owner transfers receive no alert; T07 and T10 receive the reasons described above.

All eight SQL feature records equal their graph counterparts. This verifies consistency on the fixture, without establishing better accuracy, speed or scaling.

The shared-recipient rule cannot distinguish the suspicious collection from the household payment by structure alone. Both T07 and T10 have three incoming senders in their windows. T07 additionally exceeds the amount threshold for a new recipient, so it receives a second reason. These features explain the output but do not establish a fraudulent intent.

The household case is a deliberately constructed false positive. It gives the presentation a concrete example of why the owner needs evidence and a dismiss action. No false-positive rate is inferred from this small fixture, whose scenarios were selected to demonstrate the rules rather than represent a transaction population.


## 4.2 Interface Behaviour and Data Visibility

The phone screen presents the amount, recipient and rule reasons. Show evidence displays the contributing transaction edges. Review later and Dismiss update a session-local status without changing the transaction or detector. The display separates a risk warning from a fraud verdict and keeps the review task short.

A key boundary concerns data visibility: a personal phone can observe its own financial messages but cannot infer all incoming transfers to another account. The graph example uses synthetic multi-account data. A real implementation would require an authorised institutional source for that feature; a personal-only version could use recipient history and owner amount patterns instead.

A future usability study should compare the same alerts with and without explanations, counterbalance task order and measure comprehension, decision time and review choices. Scenarios and acceptable interpretations should be defined before testing. No participant outcomes are presented in this report.


## 5. Limitations

Four limits apply to this prototype. First, the dataset contains twelve handcrafted transfers and fixed thresholds, so it cannot establish real-world detection accuracy. Second, the graph is an in-memory Python representation rather than a graph database; no database performance benchmark was run. Third, multi-account features rely on synthetic visibility beyond a personal phone's own SMS. Fourth, the artifact is a local browser simulation with no native Android ingestion, banking connection, persistent review backend or participant study.

Scenario labels are author-created examples and are excluded from the detector. An unexplained balance difference or suspicious relationship does not prove fraud. Review choices are interface state only: dismissing a warning does not create a verified label or retrain any model.


## 6. Conclusion and Future Work

The project demonstrates an explainable financial safety workflow for a DumbPhone-style interface. SQLite and graph implementations compute identical features for all eight owner transfers. Two alerts expose both the usefulness and the limits of transparent rules: a planted suspicious collection receives two reasons, while a legitimate household collection receives one. The contribution is a small, reproducible integration of transaction relationships, visible evidence and user review actions.

Future work should prioritise a controlled user study of explanation comprehension and review decisions. A later technical study could evaluate independently labelled transactions with chronological splits and compare equivalent SQL and graph features under controlled workloads. Native Android SMS ingestion could support personal-only alerts, while broader relationship analysis would require a separately authorised data source.


## References


## References
1. Akoglu, L., Tong, H., &amp; Koutra, D. (2015). Graph based anomaly detection and description: a survey. Data Mining and Knowledge Discovery, 29, 626-688. doi:10.1007/s10618-014-0365-y.
2. Miller, T. (2019). Explanation in artificial intelligence: Insights from the social sciences. Artificial Intelligence, 267, 1-38. doi:10.1016/j.artint.2018.07.007.
3. Ribeiro, M. T., Singh, S., &amp; Guestrin, C. (2016). Why Should I Trust You?: Explaining the Predictions of Any Classifier. ACM SIGKDD, 1135-1144. doi:10.1145/2939672.2939778.
4. Saito, T., &amp; Rehmsmeier, M. (2015). The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets. PLOS ONE, 10(3), e0118432. doi:10.1371/journal.pone.0118432.
5. SQLite. SELECT documentation and query planner documentation. https://www.sqlite.org/lang_select.html and https://www.sqlite.org/queryplanner.html. Accessed 12 December 2026.
6. Python Software Foundation. sqlite3 and http.server documentation. https://docs.python.org/3/library/sqlite3.html and https://docs.python.org/3/library/http.server.html. Accessed 12 December 2026.
7. Mohima Sharmin. (2026). DumbPhone Financial Safety academic prototype. Bundled analysis.py, app.py, index.html and synthetic transactions.csv. Project implementation accompanying this report.

## Table 1 data

| ID | Recipient | BDT | Senders | New | Reasons | Category |
| --- | --- | --- | --- | --- | --- | --- |
| T01 | GROCERY | 450 | 1 | True | 0 | None |
| T02 | TRANSPORT | 120 | 1 | True | 0 | None |
| T03 | GROCERY | 600 | 1 | False | 0 | None |
| T04 | FRIEND | 800 | 1 | True | 0 | None |
| T07 | NEW_RECIPIENT | 9000 | 3 | True | 2 | High |
| T10 | HOUSEHOLD | 1800 | 3 | True | 1 | Review |
| T11 | GROCERY | 550 | 1 | False | 0 | None |
| T12 | FRIEND | 700 | 1 | False | 0 | None |
