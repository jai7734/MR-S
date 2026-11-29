# MR. S Product Architecture

## Stack and layout
React + TypeScript + Vite + Tailwind CSS, Lucide icons, Recharts. `src/App.tsx` owns global state and the five-tab shell; feature tabs live under `src/components/{vision,voice,market,planner,livestock}` and shared architecture UI under `src/components/system`. Domain contracts are in `src/types/mrs.ts`; deterministic local demo data and calculations are in `src/data/mockData.ts`.

## API contract
Mock Mode is the default and must work offline without credentials. Mock adapters return the typed diagnosis, weather, market, and agent response structures in `src/types/mrs.ts`. Live mode sends `POST http://localhost:8000/api/v1/analyze` with `{ image?: string, query?: string, language: 'en'|'ta'|'te', context?: Record<string, unknown> }` and expects a JSON response matching `AnalyzeResponse`. Calls fail visibly and preserve mock data if the local service is unavailable. No secrets belong in this client.

## Component map
- `vision/`: sample/photo selection, two-stage diagnosis, structured report, remedies and safety gate.
- `voice/`: simulated VAD, routing trace, multi-intent response, reliability telemetry.
- `market/`: hazard alerts, forecast, mandi validation and spatial arbitrage.
- `planner/`: phenology stage calendar, PHI linkage and technique cards.
- `livestock/`: herd profile, circular input calculator, health triage and directory.
- `system/`: System Brain architecture and tier drawer.

Keep agronomic recommendations framed as demo guidance and show deterministic safety gates where specified. All controls should have a visible state change; avoid dead-end placeholder actions.
