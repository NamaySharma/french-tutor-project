# French tutor: PRD (what we are building)

Draft 1, 22 Dec 2026. This says **what** the tutor must do, not how it is built.

## Problem
Learning French alone fails for three reasons: nobody tracks what I actually know, nothing adapts when I struggle, and it is easy to stop. Classes help, but nobody helps me revise between them.

## User
One person: me. Main use: general conversation. I plan to join a class at A2.1.

## Goal
A personal tutor that knows my level in each skill, teaches what is missing, makes me practise, and adapts. When my class starts, it becomes my after-class tutor.

## Not in scope
- Being my only route to C1
- Other users, accounts or payments
- Official certification, or reliable pronunciation scoring
- A custom app or website in the first version

## Features
**Must** = first version. **Should** = before the class starts. **Later** = after that.

| # | Feature | What it does | Done when | Priority |
|---|---|---|---|---|
| F1 | Level check | Tests listening, reading, writing and speaking separately, against CEFR levels in the DELF format | Each skill has a level, a score and the evidence behind it. No level is assumed | Must |
| F2 | Learning plan | Turns gaps into an ordered plan | Every topic in the plan points to a gap found by F1 or a later session | Must |
| F3 | Daily session | About 30 minutes: review, one concept, listening, conversation, wrap-up | I can start without choosing anything, and the session follows today's plan | Must |
| F4 | Explain | Teaches grammar and concepts in simple words, and tries another way if I'm lost | A concept is explained, then used by me in my own sentence | Must |
| F5 | Conversation | Holds a spoken conversation at my level | 5 minutes in French without jumping above my level | Must |
| F6 | Correct | Relaxed while I talk, strict afterwards | Real mistakes are caught, and correct sentences are left alone | Must |
| F7 | Remember | Keeps my levels, mistakes, phrases and session history | The next session uses what happened in the last one | Must |
| F8 | Revise and test | Brings things back at the right time | A repeated mistake returns as practice until I use it correctly in conversation | Should |
| F9 | Class support | Takes my notes, handouts or photos and builds revision, homework help and extra tests | Everything it makes can be traced back to my notes. Nothing is invented | Should |
| F10 | Cadence | I set days and minutes. The plan adjusts, and missed days are easy to recover from | Changing the cadence changes the plan | Should |
| F11 | Find material | Picks videos and articles at my level (YouTube, TV5 Monde, articles, or made by the tutor) | I understand most of it, with a few new words | Later |
| F12 | Progress report | Shows honestly where I stand in each skill | Based on test and session evidence, not on encouragement | Later |

## What it must cover
- All of A1: sounds, basic grammar, sentences, daily-life topics, common verbs, first past tense
- Then A2, following my class
- Method: frequent phrases first, a lot of understandable input, short grammar explanations used in speech straight away

## Information it needs
- My level per skill, with evidence
- Topics: not started, learning, mastered
- Mistakes: what, when, how often
- Phrases and when to review them
- Session history
- Class notes and homework
- My cadence

## Rules
- Never raise my level or mark something "mastered" without evidence
- Say so when it is not sure
- Ask before deleting or overwriting anything
- My personal data and exam papers never go on GitHub
- Must be able to move to another model later without starting again

## How we know it works
- **The tutor:** passes a fixed set of tests (correct marking, right level, right use of its tools, no invented content)
- **My French:** the level check is repeated and compared
- **The habit:** sessions done compared with sessions planned

## Open questions
1. Is this the right list for the first version?
2. How many days a week, and how long?
3. Is voice needed from the first version, or can it start in text?
