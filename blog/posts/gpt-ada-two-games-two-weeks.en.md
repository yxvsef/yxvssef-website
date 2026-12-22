---
title: GPT-Ada Built Two Games in Two Weeks: What Changes for Indies
slug: gpt-ada-two-games-two-weeks
lang: en
translation: gpt-ada-dos-juegos-dos-semanas
date: 2026-12-22
category: AI Games
description: OpenAI unveiled GPT-Ada on 21 December with two playable Unreal prototypes built in about two weeks. What the AI actually did, what it did not, and what a small team should try now.
cover: /blog/covers/gpt-ada-games.svg
cover_alt: Original yxvssef cover about GPT-Ada building games in Unreal
---
On 21 December 2026 OpenAI unveiled **GPT-Ada**, its most advanced model yet, and it did so with a demo that matters more than any benchmark: two playable game prototypes, built in about two weeks inside Unreal Engine. Not videos. Games you can download and play.

For solo developers and small teams, this is the story of the month. Not because AI replaces anyone tomorrow, but because it moves the bottleneck.

## The two games

**CRITTERZ** turns an animated film still in production into an interactive adventure. The team started from film fragments and production art, and GPT-Ada helped rebuild Skye, the main character, in 3D, along with the island, vegetation and environments. The hard part was not drawing her: it was making her move like herself when the player does something that never happens in the film, even shaking water off after leaving a pond, in character.

**Bite Size Town** is the opposite: no prior story, just a stapler that devours objects and grows until it can eat the house. It sounds like a joke, but it hides the serious technical problem: more than 600 3D objects, each prepared to break believably according to its shape and material, integrated into Unreal's Chaos physics system.

## The number to remember

One CRITTERZ mission went from design to playable in roughly **one hour**. And a single object, a wooden duck with 53 fracture components (16 large pieces and 37 small fragments), was created and animated in about four hours with GPT-Ada and Codex.

That does not mean "a game in an hour". It means iteration, where small projects usually die, gets brutally compressed. Testing an idea stops costing a week.

## What the AI actually did

- Rebuild **editable** 3D characters and environments inside a professional engine, not closed images.
- Build tools for artists: with Codex they created Character Studio to adjust Skye's brows, eyelids, mouth and fur in real time.
- Prepare destruction physics: fractures, collisions, and the inner wood surfaces you only see when something breaks.
- Write code and wire systems together: character placement on the map, dialogue, objectives.

The key word is **editable**. A generated video cannot be fixed without regenerating it. A 3D object in Unreal can: open it, tweak it, keep it. That is the difference between a pretty demo and a workflow.

## What it did not do

GPT-Ada is not available to the public: OpenAI reserves it for selected organisations through its Voyager programme, with partners such as Epic Games, AMD and Shopify. It did not supply taste either: a human team chose which ideas deserved to survive after testing dozens, guided by technical design, lighting and physics specialists.

And mind the numbers: these are times reported by OpenAI itself, with no controlled comparison against a traditional team. These are research prototypes, not polished commercial games.

## What an indie should do with this

- **Do not wait for GPT-Ada.** The lesson already applies with today's tools: coding agents inside the editor, editable generated assets and disposable prototypes.
- **Prototype in hours, not weeks.** If a mechanic is not fun in its ugly version, no art will save it. AI makes exactly that test cheaper.
- **Invest in direction, not volume.** When generating is cheap, judgement is worth more: what stays, what gets deleted, and why.
- **Watch rights and rules.** Generated assets, resemblance to someone else's IP and store policies: check before publishing, not after.

## Conclusion

GPT-Ada does not prove AI makes games on its own. It proves something more useful: a small team with a strong model inside the engine can iterate at a speed that used to require a whole studio. For indies, the edge will no longer be having more hands. It will be better taste and faster decisions.

Sources: [Mundo IA on the two GPT-Ada games](https://www.mundoia.com.ar/openai-gpt-ada-creacion-videojuegos-unreal-engine/) and [El Chapuzas Informático on GPT-Ada](https://elchapuzasinformatico.com/2026/12/gpt-ada-desarrollo-software-hardware-videojuegos/). Related: [AI agents in Fortnite UEFN](/blog/fortnite-uefn-ai-agents-2026.html). Want a prototype or tool like this? [Request a quote](/#quote).
