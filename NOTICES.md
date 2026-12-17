# Third-party notices and upstream inspiration credits

This file keeps **bundled third-party code licenses** strictly separate from **upstream inspiration credits** for clean-room original skills.

---

## 1. Bundled or adapted third-party code and packs

**None.** This distribution contains **zero** imported third-party packs, vendored skill bodies, copied templates, datasets, telemetry scripts, or third-party code. All 25 skill folders and standard-library helper tools are original Lunar Park work released under the root [LICENSE](LICENSE) (MIT).

---

## 2. Upstream inspiration credits (original clean-room design — no upstream text or code copied)

We accurately credit the creators and public projects whose problem spaces or architectural patterns inspired these clean-room skills:

- **Prompting, verification, and alignment mechanics** (`qa-review`, `true-north`, `align`, `rage`): studied public architectural ideas from Lauren Tan (`@poteto`) in [`cursor/plugins/pstack@aa9d1dfec8a1`](https://github.com/cursor/plugins/tree/aa9d1dfec8a1/pstack), [`poteto/noodle`](https://github.com/poteto/noodle), and [`poteto/verification-skill-example`](https://github.com/poteto/verification-skill-example).
- **Rage-prompting cadence** (`rage`, `xqc`, `rage-prompt`): cites directly verified primary December 2026 live stream clips in `skills/rage/references/xqc-source-analysis.md`, keeping directly observed phrases clearly separated from curated additions and third-party commentary.
- **Visual design, brand direction, design systems, slides, and UI/UX evaluation** (`brand-and-visual-design`, `design-systems`, `slide-decks`, `ui-ux-craft`): inspired by design-agent problem spaces explored by ClaudeKit ([`mrgoonie/claudekit-skills`](https://github.com/mrgoonie/claudekit-skills)) and Next Level Builder ([`nextlevelbuilder/ui-ux-pro-max-skill`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)); authored independently from first principles and public standards (W3C Design Tokens, WCAG 2.2 AA, modern CSS/Tailwind).
- **Portable music brief prompting** (`music-prompting`): inspired by structured music-captioning workflows popularized by MiniMax ([`MiniMax-AI/MiniMax-Music3`](https://github.com/MiniMax-AI/MiniMax-Music3), [`MiniMax-AI/skills`](https://github.com/MiniMax-AI/skills)); authored independently as a model-agnostic prompting workflow without any third-party templates, assets, or restricted community-license terms.
- **Media asset preparation and deterministic browser motion video** (`media-asset-prep`, `web-motion-video`): inspired by programmatic browser-rendered video and media-prep workflows popularized by HeyGen ([`heygen-com/hyperframes`](https://github.com/heygen-com/hyperframes)); authored independently from open browser, FFmpeg, EBU R128, and media-licensing standards with zero telemetry, SDK wrappers, or copied components.
- **JS/TS lint hygiene and linter integration** (`js-ts-lint-hygiene`): inspired by anti-slop JS/TS static-analysis concepts from Dillon Mulroy ([`dmmulroy/anti-slop`](https://github.com/dmmulroy/anti-slop)); authored independently around standard ESLint, Oxlint, Biome, and TypeScript tooling without bundling third-party plugins or installers.
- **Standalone workflow skills** (`grill-me`, `audit`, `level-up`, `extract`, `director`): clean-room standalone Lunar Park workflows designed to work in an empty folder without external OS templates, private CLIs, account scanning, or implicit delegation.
