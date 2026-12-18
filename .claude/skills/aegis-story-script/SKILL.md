---
name: aegis-story-script
description: >
  Write, revise or review a narrated story script (a video, podcast or audio story) from
  a story bible and an outline. Use whenever the owner asks to draft a script, rewrite a
  draft, review a script, add or change story beats, or check a script for holes, pacing
  or facts. Loads the bible, outline and scene spec first, gives every scene an
  emotional target, keeps four ledgers, and runs a cold read before anything is called done.
---

# AEGIS story script

Design the story first with `aegis-storytelling`; this skill drafts and reviews. Working form: [[Story Script Template]] stages 6 to 8.

Treat the story as a project folder, not a chat. The bible, outline, scene spec and each draft are separate Markdown files in one story folder (`<story-folder>`). Read only what each task needs, every time.

Method sources: the ClaudeWorld creative writing guide (production bible, scene spec, "react, don't accept", a "no" list), and two MIT repos used for technique only: danjdewhurst/story-skills (promise and payoff checks, report before edit) and geobond13/fiction-forge (cold read with a reader ledger and severities). **Read any third-party skill in full before installing it.** fiction-forge, for example, starts a Python server when its folder opens in Claude Code.

## 1. Load before writing a word

| File | Why |
|---|---|
| `Story Bible.md` | rules of the world, characters, theme |
| `<Episode> Outline.md` | beats, plus a running list of the owner's calls on the last draft |
| `Scene and Audio Spec.md` (if any) | narration speed, shot or scene length, pattern breaks |
| the latest draft and its review file | what changed and why |

Search the vault's `decisions.md` for the story before treating a call as open. If the owner already decided it, use the decision and cite its date.

## 2. Ask, don't assume

Before drafting, list the calls the draft depends on that the owner has not made. Batch them in one message. A gap gets a ⚑ in the draft and a line in the notes, never a quiet invention. Story content may be invented; facts about the real world may not.

## 3. Scene spec, one per beat

Every scene gets, in a planning table before prose:

- **When and where.**
- **Emotional target:** the one thing the audience should feel. A scene with none gets cut or merged.
- **What changes:** a win or a loss, and its cause. Wins come from something the lead learned or did. Alternate wins and losses. Three losses in a row raise a flag.
- **Rule shown:** which rule of the world the scene shows, and whether it is new.
- **Pattern break:** what changes the kind of thing on screen or in the ear, rotated.

## 4. The ledgers

Keep these in the draft's notes, updated each pass:

1. **Promise and payoff register.** Every setup and where it pays off, or "later episode". No payoff before its setup.
2. **Audience knowledge ledger.** What the audience has been told by each act. The narrator never uses a fact before the script introduces it.
3. **Count ledger.** Days, distances, supplies, anything counted. The numbers must add up across the script.
4. **Rule ledger.** Each rule of the world and the scene that first shows it.

## 5. Writing rules

- **Follow the bible's narrator rules** (point of view, tense, what the narrator may explain).
- **Follow the owner's "no" list.** Keep it at the top of the bible and apply every line. Typical entries: banned punctuation, coined capitalised names, the chosen one, copying a named work's mechanics or look.
- **Real-world facts** trace to a cited source or a live check. Invented world rules need no source but must match the bible.
- **Word budget:** set by narration speed (for example, 150 words a minute). Report the count per act.

## 5b. Line-level rules

- Each scene zooms in: where (named, not over-described), what they are doing, the raw thought, the emotion shown on the body, the exact short words.
- Plain words: short sentences, a low reading level, no hedges (if, maybe, might).
- Never narrate what the picture or sound already shows (two plus two).
- Loop openers between sections use a contrast word (but, actually, instead, turns out).
- Before production, run an audio blueprint: a rough narration with music under it, listened to for pacing, with the content words marked for stress.

## 6. Review before "done"

Run these in order, and report findings before editing anything (report, then wait for the owner's go-ahead, then fix):

1. **Cold read.** Read the draft as a first-time audience member who knows only the title. Log each issue with the moment it causes and a severity: BLOCKER (breaks the story), MAJOR (the audience will notice), MODERATE, MINOR.
2. **Ledger check.** Every promise paid or carried, no fact used early, every number adds up, every rule shown before it is named.
3. **Luck check.** List wins and losses in order. Flag runs of three losses and any unearned win.
4. **Fact check.** Every real-world claim has a source. Search before flagging a claim as unverified.
5. **Mechanical checks.** Word count per act against the budget, and a search for any punctuation on the "no" list.

Prefer cutting to adding when fixing. Over-explaining is the usual failure.

## 7. Filing

- Each round is a new draft number. Never overwrite a draft the owner has reviewed. A review sits beside its draft as `... - Review.md`.
- File drafts and reviews in the vault the same turn they are shown.
- The owner's calls go to the outline's call list and to `decisions.md`. The project page gets a state line and a `- [ ]` review task.
