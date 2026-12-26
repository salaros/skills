---
name: council
description: Convene a council of independent voices on a decision with several credible paths. Use when the user says "council", or asks for several independent opinions or dissent before choosing between options.
---

# Council

A council makes the **disagreement** behind a decision visible before the user chooses. You are the chair: you frame the question, seat the voices, and write the verdict.

A question with one right answer gets that answer, not a council.

## Mode

| Mode | Who runs | When |
| --- | --- | --- |
| Standard | 3 voices + 1 reviewer, each a sub-agent | Default |
| Cross-provider | Same seats, with the Dissenter and one other voice on other providers' models | The user asks for other models or providers |

## 1. Frame the question

Write a **brief** that a stranger could act on:

- the decision, in one neutral sentence
- the options, including "do nothing" where that is possible
- constraints, and what success looks like
- the facts that bear on it: read the two or three files or numbers that matter and quote them

Ask the user one question if the decision itself is unclear. Otherwise go on.

Done when the brief shows no preference and needs nothing from this conversation to be understood.

## 2. Commit to your own position

Tell the user, before any voice has answered: your position, your strongest reason, and the evidence that would change your mind. The verdict is measured against this, so it is written first and left as it is.

Done when the user has your position, your reason and that evidence in front of them, and no voice has started.

## 3. Seat three voices

Pick the row closest to the decision:

| Decision | Builder's lens | User's lens |
| --- | --- | --- |
| Engineering | **Maintainer**: lives with this for three years | **Operator**: ships it, runs it, gets paged |
| Product or scope | **Executor**: what gets done on Monday morning | **Newcomer**: sees it for the first time, with no background |
| Business or marketing | **Executor**: cost, time and first step | **Buyer**: why pay, why now, why not a rival |

The third seat is always the **Dissenter**: argues the strongest case against the option you committed to in step 2, and asks whether the question is the right one.

Start all three in parallel, each as a sub-agent with a fresh context. Each gets the brief and its own lens, and nothing about your position. The Dissenter's lens names the option to argue against, without saying whose it is.

```text
You hold one seat on a decision council: [SEAT], [lens].

[brief]

Argue from your lens alone; other seats cover the rest. Read-only: change nothing.
Under 250 words:
1. Position: one or two sentences.
2. Reasons: up to three, each tied to a fact in the brief. You may look up at most three things beyond it.
3. What would change your mind: a specific fact or test.
```

Where the harness cannot start sub-agents, write each seat's answer yourself, finishing each before you start the next, and do the review in step 4 yourself. The line under the verdict's heading says so, since one mind arguing every seat is a weaker council.

Done when each of the three seats has answered, or its failure is noted for the verdict.

### Cross-provider seats

A brief sent to another provider leaves this machine. Show the user the brief and the provider's name, and send it once they agree.

The other providers are the command-line agents of vendors other than your own that are installed and signed in here, such as `claude`, `codex`, `gemini` or `agy`. Read each one's `--help`, run it in its read-only mode from an empty directory, and use its default model unless the user names one. A seat whose provider fails goes to a sub-agent, and the verdict says so. With no other provider to reach, or no shell to run one in, say so and run the standard council.

## 4. Review once, blind

Shuffle the three answers, remove the seat names, and label them with labels the brief's options do not use. Give them and the brief to one sub-agent with a fresh context:

```text
Three advisors answered this brief independently.

[brief]

[the labelled answers]

Under 200 words:
1. Which claim, if wrong, would change the decision most? Check it in at most three lookups.
2. What did all three miss?
3. Where do they truly disagree, and where do they only use different words?
```

Check for yourself every factual claim that the verdict will rest on. A claim you could not check is marked as unchecked in the verdict.

Done when the review is back, and every such claim is checked or marked.

## 5. Give the verdict

```markdown
## Council: [decision]

[Only where it applies: "One agent played every seat.", or which seat ran on which provider or fell back to a sub-agent.]

**[Seat]**: [position, one or two sentences]
(one line for each seat, and yours from step 2 as **Chair, beforehand**)

**Agreed:** [what the voices reached independently]

**Disagreed:** [X] or [Y]. The real trade-off is [...]. [Evidence or test] would settle it.

**Missed by all:** [from the review]

**Recommendation:** [one option, and why. Say whether the council changed your position, and what did it.]

**Strongest dissent:** [the best case against the recommendation, at full strength]

**Tripwire:** [the signal that means this was the wrong choice]

**First step:** [one action]
```

Judge arguments, not votes: one voice with better evidence beats two without. Voices that share a model tend to share its mistakes, so agreement between them is weak evidence.

Done when every line of the verdict is filled in and the recommendation names one option.

The council ends at the verdict. Acting on it is the user's call.

The method draws on four skills. Fresh voices that see only the brief, and a chair who commits first, follow `council` from [affaan-m/ECC](https://github.com/affaan-m/ECC) (MIT). The blind review follows `llm-council` from [aiwithremy/claude-skills-llm-council](https://github.com/aiwithremy/claude-skills-llm-council), after Andrej Karpathy's LLM Council. Seats on other providers' models follow `council` from [t3dotgg/tstack](https://github.com/t3dotgg/tstack) (MIT). Seats picked by the kind of decision, a Dissenter who is always seated and the tripwire follow `marketing-council` from [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) (MIT). The text here is written for this collection.
