"""Two equivalent implementations of a small, explainable risk rule.

Synthetic scenario annotations are never inputs to the detection rules.
Amounts use integer BDT for this demo; production needs minor currency units.
"""
import csv
import sqlite3
from collections import defaultdict
from pathlib import Path

DATA = Path(__file__).parent / 'data' / 'transactions.csv'
WINDOW_MINUTES = 30
MIN_SENDERS = 3
LARGE_AMOUNT_BDT = 5000


def load_transactions():
    with DATA.open(newline='', encoding='utf-8') as stream:
        rows = list(csv.DictReader(stream))
    for row in rows:
        row['minute'] = int(row['minute'])
        row['amount_bdt'] = int(row['amount_bdt'])
    return sorted(rows, key=lambda row: (row['minute'], row['id']))


def relational_facts(rows):
    """SQL self-join inspects incoming transfers in each past time window."""
    with sqlite3.connect(':memory:') as db:
        db.execute('CREATE TABLE transfers (id TEXT PRIMARY KEY, minute INTEGER, '
                   'sender TEXT, recipient TEXT, amount_bdt INTEGER)')
        db.executemany('INSERT INTO transfers VALUES (?, ?, ?, ?, ?)', [
            (r['id'], r['minute'], r['sender'], r['recipient'], r['amount_bdt'])
            for r in rows
        ])
        db.execute('CREATE INDEX recipient_time ON transfers(recipient, minute)')
        results = db.execute('''
            SELECT current.id, COUNT(DISTINCT prior.sender),
                NOT EXISTS (
                    SELECT 1 FROM transfers earlier
                    WHERE earlier.sender = current.sender
                      AND earlier.recipient = current.recipient
                      AND earlier.minute < current.minute
                ) AS new_recipient
            FROM transfers current JOIN transfers prior
              ON prior.recipient = current.recipient
             AND prior.minute BETWEEN current.minute - ? AND current.minute
            WHERE current.sender = 'OWNER'
            GROUP BY current.id
        ''', (WINDOW_MINUTES,)).fetchall()
    return {key: {'sender_count': count, 'new_recipient': bool(new)}
            for key, count, new in results}


def graph_facts(rows):
    """An in-memory directed multigraph, indexed by recipient node.

    This is a graph representation, not a graph database benchmark.
    Each edge retains its timestamp and transaction ID.
    """
    incoming = defaultdict(list)
    for row in rows:
        incoming[row['recipient']].append(row)
    facts = {}
    for row in rows:
        if row['sender'] != 'OWNER':
            continue
        edges = incoming[row['recipient']]
        senders = {edge['sender'] for edge in edges
                   if row['minute'] - WINDOW_MINUTES <= edge['minute'] <= row['minute']}
        new = not any(edge['sender'] == row['sender'] and
                      edge['minute'] < row['minute'] for edge in edges)
        facts[row['id']] = {'sender_count': len(senders), 'new_recipient': new}
    return facts


def analyze():
    rows = load_transactions()
    sql = relational_facts(rows)
    graph = graph_facts(rows)
    alerts = []
    for row in rows:
        if row['sender'] != 'OWNER':
            continue
        facts = graph[row['id']]
        reasons = []
        if facts['sender_count'] >= MIN_SENDERS:
            reasons.append(f"{facts['sender_count']} accounts paid this recipient "
                           f"within {WINDOW_MINUTES} minutes.")
        if facts['new_recipient'] and row['amount_bdt'] >= LARGE_AMOUNT_BDT:
            reasons.append(f"First payment to this recipient in the demo history, "
                           f"and amount is at least BDT {LARGE_AMOUNT_BDT:,}.")
        if reasons:
            evidence = [r for r in rows if r['recipient'] == row['recipient'] and
                        row['minute'] - WINDOW_MINUTES <= r['minute'] <= row['minute']]
            alerts.append({**row, 'risk': 'High' if len(reasons) > 1 else 'Review',
                           'reasons': reasons, 'evidence': evidence})
    return {'transactions': rows, 'alerts': alerts,
            'sql_facts': sql, 'graph_facts': graph, 'implementations_agree': sql == graph,
            'scope': 'Synthetic multi-account data. A personal phone cannot observe '
                     'other accounts through its own SMS alone.'}


if __name__ == '__main__':
    import json
    print(json.dumps(analyze(), indent=2))
