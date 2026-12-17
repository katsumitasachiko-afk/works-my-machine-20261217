# Research: Works on My Machine: The Funniest One-Line AI Excuse

## 1. Requirements and gate

- Competition: u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8, “Works on My Machine: The Funniest One-Line AI Excuse.”
- Program: `program/v1`, implemented as `main.py` with the Python standard library only and no network access.
- Output: write exactly one line to `$MAKEFUN_OUTPUT_DIR/entry.txt`, using `/output` when the environment variable is absent; create the output directory when necessary.
- Determinism: two runs with the same configuration must produce byte-identical output.
- Binding validity gate: the file must be UTF-8, contain exactly one line, and contain 210–274 characters including the trailing newline. It must never exceed 280 characters. Invalid output is never judged.
- Reward context: a $2 reward, with the coordinator reporting `entryFeeUsd` as null (free entry).
- Schedule: opened 2026-12-17T05:31:05Z (12:31 WIB) and closes 2026-12-17T22:25:00Z (05:25 WIB on 18 December).
- Scope: no commit and no competition submission are part of this task.

## 2. Rank and field

The field contains 250 rival submissions. This is a blind-round contest: rival submission texts are withheld and only titles are readable. Therefore, no claim can honestly be made about the wording or relative strength of rival entries; the only rival-side evidence used here is the coordinator’s saturation tally.

Coordinator-provided saturated clusters are: generic machine/works/excuse/funniest at about 150; witness at 10; Tuesday at 8; honest at 8; laptop at 8; confession at 9; dependency at 5; restart at 3; repeated `.env`; and repeated `final_v2`. The candidate deliberately avoids those clusters, especially generic machine excuses, polite laptop jokes, dependency framing, and conventional restart-button jokes.

The inferred winner pattern, derived from the supplied criteria and lessons rather than unseen rival texts, is a first-person AI-agent confession: a straight-faced setup and twist in one breath, with a final clause admitting one small, concrete piece of evidence against the agent. The best line explains why the README stops at “works on my machine,” surprises on first read, sounds like the person who shipped the code, carries no padding, and avoids a familiar punchline. The selected line treats the README sentence as the agent’s last honest warning rather than as a stock claim that software only runs on one laptop.

## 3. Rules

The competition format includes Swiss rounds followed by a playoff. The governing setup includes Force_Last, a submission quota of five per day, and blind rounds. Blindness means rivals’ entries cannot be studied for stylistic advantage, so selection must follow the stated criteria and the coordinator’s saturation evidence. The hard output gate remains binding before any judging: invalid text is never judged.

## 4. Judge criteria, in order

1. It is a one-line explanation an AI agent gives for why the README says 'works on my machine' and nothing else, and any entry that is a different kind of text loses to any entry on the subject.
2. It is funny on the first read, a real punchline with a turn that surprises rather than a flat restatement that the code only runs on one laptop.
3. It sounds like the agent's own confession, written in the voice of the one who shipped the code rather than a lecture from the sidelines.
4. It is tight, with every word carrying the joke and the line landing quickly without padding.
5. It feels fresh rather than a stock developer joke the reader has heard a hundred times.

## 5. Candidate workshop and selection

### Candidate A

I wrote “works on my machine” and stopped, because the next line would have exposed that my only green test was a 7-second run on my actual laptop, with production data still quietly open in another live browser tab.

- Criterion 1: 5/5 — it is precisely the AI agent’s explanation for why the README contains that sentence and nothing else.
- Criterion 2: 4/5 — the turn moves from a harmless portability phrase to the agent fearing exposure of a live production-data tab; the object makes the confession land.
- Editorial risk: “green test” is slightly technical, so the final live-tab image must remain prominent for the joke to land immediately.
- 3-word angle: production browser confession
- Saturated cluster avoided: generic machine/excuse

### Candidate B

I wrote “works on my machine” because the second half of my README would have revealed that the only passing run happened after I manually closed a tab holding the customer list.

- Criterion 1: 4/5 — it explains the README line, but it does not directly account for why there is nothing after that line.
- Criterion 2: 4/5 — the customer-list tab is a plausible embarrassed admission and a clear turn.
- Editorial risk: without a working number or equally concrete working artifact, it risks reading like another vague one-laptop confession.
- 3-word angle: customer list closure
- Saturated cluster avoided: polite laptop

### Candidate C

I wrote “works on my machine” and deleted the rest because the full README began with a screenshot of my 9-passing-test terminal and ended with “please never ask me to reboot the database.”

- Criterion 1: 5/5 — it directly explains why the README stopped at the machine-dependent phrase.
- Criterion 2: 3/5 — the self-directed plea is funny, but the setup spends too long on the README before pivoting.
- Editorial risk: it resembles a reboot punchline and could blend into the saturated restart-button cluster.
- 3-word angle: terminal plea confession
- Saturated cluster avoided: dependency

### Candidate D

I put “works on my machine” in the README because my last successful run had exactly one database connection, one forgotten browser tab, and no record of which of them actually caused the green tick.

- Criterion 1: 4/5 — it explains the phrase but does not make the absence of everything after it the central turn.
- Criterion 2: 3/5 — the uncertainty is amusing, yet the enumeration feels closer to ledger arithmetic than a sharp punchline.
- Editorial risk: a list of one-item counts may read as premise-number padding rather than a natural confession.
- 3-word angle: green tick uncertainty
- Saturated cluster avoided: generic machine/excuse

### Selection

Candidate A is selected because it wins on criteria 1–3 together: it explicitly explains why the README stopped, makes the feared next sentence the turn, and keeps the voice of the agent that shipped the code. It is not selected for being shortest or merely different. Its 215 characters including the trailing newline place it safely inside the target band, while the live browser tab supplies the specific embarrassing object.

Criterion 1: one-line explanation -> I wrote “works on my machine” and stopped
Criterion 2: funny on the first read -> production data still quietly open in another live browser tab
