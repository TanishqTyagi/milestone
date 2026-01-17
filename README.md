# Milestone — OBD-II Diagnostics Web App (VIN + Live Telemetry)

Milestone is a full-stack diagnostics web app: a React/TypeScript frontend and a FastAPI backend that will ingest OBD-II data, normalize it, and generate actionable diagnostics (DIY vs mechanic, probable causes, next steps).

## Current Status (What Works Today)

###  VIN Decode API (Backend)
- FastAPI endpoint accepts a VIN and returns a JSON payload of decoded vehicle information.
- Uses a local VIN parser first and falls back to public VIN decoding when fields are missing.
- Output includes common fields like year/make/model (when available), region/manufacturer, and other decoded metadata.

**Example**
- Request: `POST /vin` with `{ "vin": "3MW49FF03R8E51280" }`
- Response: JSON with decoded vehicle attributes.

###  Frontend Scaffold (Vite + React + TypeScript)
- Frontend project is set up and ready for UI + connection workflows.

## Next Steps (Planned)

### [COMING SOON] OBD Connection UX (Frontend)
- Connection flow UI for:
  - Bluetooth OBD adapters (Web Bluetooth where supported)
  - Wi-Fi adapters (user connects to adapter network, then app connects to backend/agent)
  - Wired/USB (future / platform dependent)

### [COMING SOON] Live Telemetry Stream (WebSocket)
- WebSocket channel to stream OBD PIDs / diagnostic frames from the frontend (or a local agent) to the backend in real time.
- Backend will validate + normalize incoming signals and persist sessions for analysis.

### [COMING SOON] Diagnostics Pipeline (Backend)
- Rules-based triage/severity scoring before any LLM usage
- Session storage (Postgres) and optional time-series support
- Report generation for shareable diagnostics summaries

## Tech Stack

**Frontend**
- React + TypeScript + Vite

**Backend**
- FastAPI (Python)
- VIN decoding (local parsing + public decode fallback)

## Repo Structure

```text
Milestone/
  backend/   # FastAPI app (VIN decode API + future WebSocket ingest)
  frontend/  # React/TS Vite app (connection UX + dashboards)
  README.md
