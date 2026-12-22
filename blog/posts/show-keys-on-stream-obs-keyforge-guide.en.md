---
title: How to Show Your Keys on Stream with OBS: KeyForge Step-by-Step Guide
slug: show-keys-on-stream-obs-keyforge-guide
lang: en
translation: mostrar-teclas-stream-obs-keyforge-guia
date: 2026-12-22
category: OBS Tutorials
description: Learn to show keys and clicks on your stream with OBS and free KeyForge: chroma key, Browser Source, keycap themes, APM, profiles and privacy.
cover: /blog/covers/show-keys-obs-keyforge.svg
cover_alt: Original yxvssef cover with the KeyForge key overlay on an OBS scene
---
Showing your keys live is one of the cheapest upgrades you can make to a gaming channel. Your audience understands your binds, your plays gain credibility, and even a loss becomes content when viewers can see the combo you attempted. This guide takes you from zero to a working overlay in OBS with **KeyForge**, the free key visualizer by yxvssef, without spending anything and without handing your keystrokes to any server.

## Before you start: what you need

- A PC with OBS Studio and the game you plan to stream.
- KeyForge free, which already includes the key and mouse overlay, the WASD layout, 8 themes, captions, profiles and OBS chroma key.
- Five minutes for the first setup. After that, it is copy and paste per scene.

KeyForge is featherweight on purpose: no mandatory dependencies and no redraws while idle, so it never steals resources from the game mid-match.

## Step 1: choose what to show

The most common mistake is showing everything. A full keyboard overlay in an FPS turns into visual noise. KeyForge offers three layouts, and each has its moment.

- **Pill trail:** keys appear as animated pills and fade out. Ideal for tutorials, slower games and occasional shortcuts.
- **WASD cluster with mouse:** your left hand and your clicks, big and legible. The king format for FPS, MOBA and any game where movement tells the story.
- **Full keyboard plus mouse (Pro):** for strategy games, simulators and speedruns where half the audience came precisely to study your hands.

Start with WASD if you play anything competitive. You can switch layouts per profile when you change games, without rebuilding the scene.

## Step 2: connect KeyForge to OBS, free with chroma key

The free route uses the classic TV trick. Enable the green chroma-key background in KeyForge's OBS tab, show the overlay, and in OBS Studio add a **Window Capture** source pointing at KeyForge. Then apply the green **Chroma Key** filter to that source and the background disappears: only your keys remain, floating over the game.

Place the overlay where it covers nothing vital: bottom-left or bottom-right corner, away from the minimap and your health bar. Lower the opacity slightly if your game is already visually dense. And always test with a local recording before going live: two minutes of testing saves you from the classic “we can see the green background” in front of your audience.

## Step 3: the Pro route, transparent Browser Source

If you stream often, window capture has two frictions: it depends on the window existing, and it sometimes drags edges along. **KeyForge Pro, €4.95 as a one-time payment**, removes both with a transparent **Browser Source** served from your own PC. Start the local server in the OBS tab, add a Browser source in OBS with the local address the app gives you, and the overlay comes in with a truly transparent background, no chroma and no cropping.

That address is 127.0.0.1, your own machine: the source never reaches the internet and nobody else can connect to it. It is the same privacy principle as the whole tool, applied to OBS.

## Step 4: make it look like part of your channel

A generic overlay shows. KeyForge includes **26 keycap themes** with materials drawn in code: Realistic Black, Solid White, Glass Frost, Isometric, Vintage Cream, Old Typewriter, 1984 Beige, Carbon Fiber, Brushed Steel, Walnut Wood, White Marble, Leather, PBT Pastel and SA Sculpted. The free version ships 8 themes, including Realistic Black and Solid White; Pro unlocks all 26, custom colours, and glass, isometric and realistic finishes on top of any theme.

Practical advice: pick a theme that contrasts with your game, not with your taste. Light keycaps over dark games, dark ones over bright scenes. If your channel has brand colours, use Pro's custom colours so the overlay looks designed by the same designer. And turn on captions so shortcuts like Ctrl+S read as “Save”: your audience should not have to decode combinations.

## Step 5: APM and profiles, the overlay that works alone

Two features turn the overlay from decoration into a channel tool. The **APM meter** shows your actions per minute live, with most-used keys and session stats. In strategy, rhythm games and speedruns, APM creates a parallel scoreboard the audience comments on and compares across matches. Pro adds the key heatmap, perfect for showing where your hand really lives.

**Per-game profiles** store a theme and layout for each title. Cycle them with F9 on the fly or, in Pro, let KeyForge detect the foreground window and switch by itself: launch your FPS and the dark WASD appears; open the strategy game and the full keyboard in Vintage Cream takes over. You play, the scene adapts.

You can also share your style as one short export code, handy if you have an editor, a second PC, or want to pass your setup to another streamer.

## Step 6: privacy before going live

A visualizer listens to your keyboard, so configure it like your camera: thinking about what must never be seen. KeyForge processes keystrokes **locally, with no telemetry and no uploads**, and adds three locks for real streams.

- **Privacy mode:** masks letters and digits while you type, so a password never appears on screen.
- **Per-key blacklist:** blocks keys that must never be shown.
- **Hotkeys-only mode:** shows combinations only, ideal if you chat a lot during the stream.

Always enable privacy mode. It is one of those options you never miss until the day it saves a channel.

## Common mistakes and how to avoid them

- **Overlay too big.** If it competes with the game, it is too much. Start small and grow only if the audience asks.
- **Green background visible.** Almost always the Chroma Key filter missing or applied to the wrong source. Check your test recording.
- **Theme blending into the game.** Fix contrast before size.
- **Showing your chat typing.** If you type a lot live, use hotkeys-only or privacy mode.
- **Testing on stream.** Every scene change gets tested in a local recording. No exceptions.

## Free or Pro: which fits you

The free version already gives you the full overlay, WASD, mouse, 8 themes, APM, profiles and OBS chroma key, forever. Pro, at €4.95 once with no subscription, adds all 26 themes with custom colours, the full keyboard, the transparent Browser Source, automatic unlimited profiles and the heatmap. If you stream every week, it is one of the few channel upgrades that cost less than a takeaway coffee.

Download KeyForge free on [GitHub](https://github.com/yxvsef/free-key-visualizer), build your scene in five minutes and debut your overlay on your next stream. Related: [KeyForge vs Keyviz, an honest comparison](/blog/keyforge-keyviz-alternative-free-key-visualizer.html). Want a custom tool for your channel? [Request a quote](/#quote).
