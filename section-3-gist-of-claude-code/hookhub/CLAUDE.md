# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

@AGENTS.md

## Commands

```bash
npm run dev     # next dev (Turbopack) on http://localhost:3000
npm run build   # production build — also runs type checking
npm run start   # serve the production build
npm run lint    # ESLint 9 flat config (eslint.config.mjs)
npx tsc --noEmit  # type-check only
```

There is no test framework set up yet.

## Stack and versions

Next.js 16.4 (App Router only, no `pages/`), React 19.3, TypeScript (strict), Tailwind CSS 4.3. These are newer than most training data — check `node_modules/next/dist/docs/` (`01-app/` covers App Router; `02-guides/` has topic guides) before using any Next.js API.

## Architecture notes

- **Routing:** everything lives under `app/`. `app/layout.tsx` is the root layout; `app/page.tsx` is `/`. The project is still the `create-next-app` starter, so the real app hasn't been built yet.
- **Typed route props:** layouts and pages use the global `LayoutProps<"/route">` / `PageProps<"/route">` helpers that Next generates (types land in `.next/types` and `.next/dev/types`, both included by `tsconfig.json`). Don't hand-write prop interfaces for these.
- **`cacheComponents: true`** (in `next.config.ts`): Cache Components / Partial Prerendering is on. Dynamic data access (`cookies()`, `headers()`, uncached fetches, etc.) has to be wrapped in `<Suspense>`, or cached with `"use cache"`. Otherwise the build fails. See `01-app/01-getting-started/08-caching.md` and `02-guides/migrating-to-cache-components.md`.
- **`partialPrefetching: true`** and **`experimental.agentFeedback: true`** are also on. `agentFeedback` is why `next dev` rewrites `AGENTS.md`; commit that file rather than reverting it.
- **Tailwind:** there is no PostCSS config. CSS goes through the `@tailwindcss/turbopack` loader set in `next.config.ts` → `turbopack.rules`. Theme tokens are declared with `@theme inline` in `app/globals.css` (CSS-first Tailwind v4 config, no `tailwind.config.js`). Dark mode uses `prefers-color-scheme`.
- **Fonts:** Geist and Geist Mono come from `next/font/google` in the root layout and are exposed as `--font-geist-sans` / `--font-geist-mono`, which map to Tailwind's `font-sans` / `font-mono`.
- **Imports:** the `@/*` path alias points to the project root.
