# Five Minute Classroom Demonstration

## 1 Explain the idea

“This project explores an explainable financial safety assistant for a minimal DumbPhone interface. The artifact is a local browser simulation using fictional transactions.”

## 2 Show the suspicious collection

Open the demo. Point to T07 and its BDT 9,000 amount. Read its two reasons. Select **Show evidence** to display three accounts sending to the same recipient within 30 minutes. Select **Review later** and show the resulting status.

Explain that other-account transfers are available only because this is a synthetic dataset; a personal phone's SMS would not provide them.

## 3 Show the legitimate warning

Select **Show evidence** for T10. Explain that a legitimate household collection can look structurally similar. Dismiss it. This illustrates why an alert asks for review rather than declaring a person or payment fraudulent.

## 4 Explain graph and relational methods

“SQL counts incoming senders using a self-join. The graph representation follows incoming edges to the recipient. Both calculate the same features and agree on this fixture. We have not conducted a database speed benchmark.”

## 5 State what remains to evaluate

“The next research step is a user study measuring whether explanations improve comprehension and review decisions. This prototype does not establish real-world detection accuracy.”

## Likely questions

**Is this a real DumbPhone app?** It is a phone-like browser demonstration. Native Android integration is future work.

**Does it use AI or API keys?** No. It uses deterministic rules and the Python standard library.

**Why use graphs?** Relationships are easy to show as accounts and transfer edges. SQL can derive the same features; the demo includes both.

**What does High mean?** Two demonstration rules triggered. It is not a fraud probability.

**Why can the household payment trigger an alert?** Three senders pay the same recipient within the window. The simple rule cannot infer their legitimate purpose.

**What happens when I dismiss?** A status is recorded in this browser tab. No transaction is changed and no model is retrained.

**Where are the results?** The repository records exact functional outputs for the synthetic examples. Accuracy and participant results have not been measured.
