# DumbPhone Financial Safety

A small academic prototype of a distraction-free financial safety assistant. It shows understandable transaction risk alerts and lets the user review or dismiss them. It is a browser simulation of a phone interface, not an Android launcher or a production fraud detector.

**Student:** Mohima Sharmin, ID 221-15-5855, Daffodil International University.

## Report and presentation

- [Seven-page CSE311 report](report/DumbPhone_CSE311_Project_Report.pdf), following the supplied sample's evaluation sheet, typography, section structure and figure layout.
- [Editable report prose](report/report-source.md).
- [Five-minute presentation guide](docs/presentation-guide.md).

The report retains the sample's course teacher, semester and section fields. Student name and ID come from the supplied Paper Correction project. Assessment marks and signature fields remain blank.

## Run

Requires Python 3.9 or newer. No package installation, API keys, internet connection or paid services are needed.

```sh
python3 app.py
```

Open **http://127.0.0.1:8765** in a browser. Stop the server with Ctrl+C. Run the command from this folder. The server binds only to your computer.

To inspect the analysis without the interface:

```sh
python3 analysis.py
```

## What is implemented

- Twelve explicitly synthetic transactions involving an owner and fictional counterparties.
- SQLite relational queries and a separate directed multigraph implementation in Python.
- Equivalent features: distinct senders to a recipient in the previous 30 minutes, and whether the recipient is new in the available history.
- Two transparent rules: at least three senders in the time window; a first payment of at least BDT 5,000.
- Plain-language reasons and the transaction edges supporting each alert.
- Review and dismiss choices stored in browser session storage. Reset removes them.

The amount and sender thresholds are chosen for the demonstration, not learned or validated. Risk labels are rule categories, not probabilities.

## Demonstration results

With the bundled data, both implementations produce identical features for all eight owner transactions. T07 triggers both rules and T10 triggers the shared-recipient rule. T10 is annotated as a legitimate household payment, illustrating that shared relationships can cause false positives. Scenario annotations are not used by the detector.

These are functional observations on twelve hand-created records. They are not accuracy measurements, evidence of generalisation, or a database performance benchmark. No participant study has been conducted.

## Important data boundary

The synthetic data includes transfers by other accounts. A standalone personal phone cannot recover these through its own SMS. A future real system would need an authorised institutional data source for multi-account features. Personal-only alerts could instead use recipient history and amount patterns visible to the owner.

The demonstration does not read SMS, access contacts or accounts, send or block payments, use AI APIs, or upload data. No original launcher source or personal financial records are included.

## Files

| File | Purpose |
| --- | --- |
| `app.py` | Local HTTP server |
| `analysis.py` | Data loading, SQL and graph feature extraction, alert rules |
| `index.html` | Minimal phone interface, evidence view and review controls |
| `data/transactions.csv` | Fictional demonstration records |
| `docs/project-brief.md` | Report scope and proposed evaluation |
| `docs/presentation-guide.md` | Short classroom demonstration script |
| `docs/verification.json` | Recorded functional verification and exact fixture outputs |
| `report/` | Final PDF and editable report prose |

## Academic scope

This is a one-day demonstrator for a report on an explainable DumbPhone fraud assistant. The report should distinguish implemented functions, observed demo outputs and proposed research. A real deployment, user study, graph database benchmark and machine-learning model are future work.

## GitHub upload

Upload this folder's contents to your repository. The project has no credentials or external service configuration. `.gitignore` excludes common local environment files and generated databases; it does not replace checking any files you add later. Do not add personal SMS exports or private screenshots.

