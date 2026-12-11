# PitPulse AI — Technical Design Diagrams

DEV deliverable | As-built supplement to [Software Architecture Specification](Software_Architecture_Specification.docx) | baseline `b7e0b4b926215fb27af804a07b79360b5a2c0d5d`.

Diagrams below use GitHub-rendered Mermaid source. They document existing modules and interfaces, not proposed new services. Where the earlier deployment view mentions PostgreSQL, the as-built persistence is in-memory and JSON caching. The project has no database server, user account service, or live race-streaming UI.

## 1. System context

```mermaid
flowchart LR
    U[End User] -->|Select session and analyze| P[PitPulse AI]
    P -->|Historical results and timing requests| F[FastF1 / F1 historical archive]
    P -->|Timing and results requests| J[Jolpica via FastF1 Ergast]
    F -->|Available telemetry and race data| P
    J -->|Available lap and pit data| P
    D[Seeded demo dataset files] -->|Fictional fallback data| P
    P -->|JSON export| X[Browser download / local filesystem]
    P -->|Charts, estimates, errors| U
```

The FastF1 library runs inside the app adapter; the external archive and Jolpica are data sources. Seed files are bundled application data, shown as a source at the logical boundary, not a separately deployed service. External source availability varies; the README documents the authentication limitation.

## 2. Deployment diagram — current local release

```mermaid
flowchart TB
    U[End User]
    subgraph Local[Developer or demo workstation]
        subgraph Client[Browser]
            UI[React application]
            DL[Local JSON download]
        end
        subgraph Front[Node / Vite development server :5173]
            V[Vite static assets and API proxy]
        end
        subgraph Back[Python / Uvicorn :8010]
            API[FastAPI application]
            MOD[Analytics and strategy modules]
            REP[Session repository and adapters]
            MEM[(In-process session cache)]
        end
        FILE[(backend/cache/processed JSON)]
        HC[(backend/cache/fastf1)]
        SEED[(Bundled demo JSON)]
    end
    EXT[External historical F1 services]
    U --> UI
    UI -->|HTTP /api| V
    V -->|Proxy REST / JSON| API
    API --> MOD
    API --> REP
    REP <--> MEM
    REP <--> FILE
    REP <--> HC
    REP --> SEED
    REP <-->|HTTPS when online| EXT
    UI --> DL
```

Ports are the repository defaults. The frontend production build emits `frontend/dist/`; hosting that build requires an API proxy or appropriate API routing and CORS configuration. No deployed cloud URL is assumed. See [Build & Deployment Instructions](Build_Deployment_Instructions.md).

## 3. Architecture layout

```mermaid
flowchart TB
    UI[Presentation: React pages, charts and AnalysisContext]
    API[Application: FastAPI routes and validation]
    subgraph Analytics[Analytics and strategy]
        LAP[laps.py]
        TEL[telemetry.py]
        ST[stints.py]
        SIM[simulator.py]
    end
    REP[Data access: SessionRepository]
    FF[fastf1_adapter.py]
    SD[seed_adapter.py]
    MODELS[Normalized Pydantic models]
    CACHE[(Memory and JSON cache)]
    EXP[Browser export.js]
    UI <-->|REST / JSON| API
    UI --> EXP
    API --> LAP
    API --> TEL
    API --> ST
    API --> SIM
    API --> REP
    SIM --> LAP
    SIM --> ST
    ST --> LAP
    REP --> FF
    REP --> SD
    REP <--> CACHE
    REP --> MODELS
    FF --> MODELS
    SD --> MODELS
    LAP --> MODELS
    TEL --> MODELS
    ST --> MODELS
    SIM --> MODELS
```

This is a logical layered architecture; dependencies denote calls or type use, not distinct microservices. The React application communicates with the API, never directly with FastF1. Export is client-side.

## 4. Component diagram — FastAPI application service

```mermaid
flowchart LR
    WEB[React API client]
    subgraph Service[FastAPI application service]
        MAIN[main.py: app, CORS, error handlers]
        ROUTES[api/routes.py: validation and orchestration]
        CATALOG[Catalog endpoints]
        OVER[Load and overview endpoints]
        TELE[Telemetry endpoint]
        STR[Strategy baseline and simulate endpoints]
        ERR[errors.py: domain errors]
        REPO[SessionRepository]
        LA[laps.py]
        ST[stints.py]
        TE[telemetry.py]
        SI[simulator.py]
        MODEL[data/models.py]
        MAIN --> ROUTES
        MAIN --> ERR
        ROUTES --> CATALOG
        ROUTES --> OVER
        ROUTES --> TELE
        ROUTES --> STR
        CATALOG --> REPO
        OVER --> REPO
        OVER --> LA
        OVER --> ST
        TELE --> REPO
        TELE --> LA
        TELE --> TE
        STR --> REPO
        STR --> SI
        STR --> ST
        STR --> LA
        REPO --> MODEL
        SI --> MODEL
    end
    WEB <-->|HTTP JSON| MAIN
```

| Interface | Method and path (prefix `/api`) | Responsibility |
|---|---|---|
| Health | GET `/health` | Service readiness |
| Catalog | GET `/seasons`, `/seasons/{season}/events`, `/seasons/{season}/events/{rnd}/drivers` | Available selections |
| Load | POST `/analysis/load` | Select session, resolve data, validate drivers, return overview |
| Overview | GET `/analysis/{key}/overview` | Change selected drivers without reloading session |
| Telemetry | POST `/analysis/{key}/telemetry` | Compare laps, return available channels and timing or lap-only result |
| Baseline | GET `/analysis/{key}/strategy/baseline` | Actual strategy and fitted assumptions |
| Simulation | POST `/analysis/{key}/strategy/simulate` | Validate scenario and calculate result |

## 5. Class hierarchy and relationships — normalized data and strategy models

```mermaid
classDiagram
    direction TB
    class BaseModel
    class EventInfo
    class DriverInfo
    class Lap
    class PitStop
    class Availability
    class SessionData {
        +key: str
        +drivers: list
        +laps: list
        +pit_stops: list
        +driver(code)
        +laps_for(code)
    }
    class LapTelemetry {
        +driver: str
        +lap: int
        +distance: list
    }
    class SessionRepository {
        +load(season, rnd, session)
        +get(key)
        +lap_telemetry(data, driver, lap)
        +clear_memory()
    }
    class Fallback {
        +requested: str
        +reason: str
    }
    class LoadResult {
        +cached: bool
    }
    class LoadRequest
    class TelemetryRequest
    class SimulateRequest
    class StrategyRequest
    class CompoundModel {
        +base_s: float
        +deg_s_per_lap: float
        +curve_s_per_lap2: float
        +life_laps: int
    }
    class DriverModel {
        +driver: str
        +total_laps: int
        +actual_pit_laps: list
        +actual_compounds: list
    }
    BaseModel <|-- EventInfo
    BaseModel <|-- DriverInfo
    BaseModel <|-- Lap
    BaseModel <|-- PitStop
    BaseModel <|-- Availability
    BaseModel <|-- SessionData
    BaseModel <|-- LapTelemetry
    BaseModel <|-- Fallback
    BaseModel <|-- LoadResult
    BaseModel <|-- LoadRequest
    BaseModel <|-- TelemetryRequest
    BaseModel <|-- SimulateRequest
    BaseModel <|-- StrategyRequest
    BaseModel <|-- CompoundModel
    BaseModel <|-- DriverModel
    SessionData "1" *-- "0..*" DriverInfo
    SessionData "1" *-- "0..*" Lap
    SessionData "1" *-- "0..*" PitStop
    SessionData "1" *-- "1" Availability
    DriverModel "1" *-- "0..*" CompoundModel
    LoadResult "1" --> "1" SessionData
    LoadResult "1" --> "0..1" Fallback
    SessionRepository ..> LoadResult : returns
    SessionRepository ..> LapTelemetry : retrieves
    SimulateRequest ..> StrategyRequest : mapped by route
```

Analytics modules are functions, not invented service classes. `Stint` and strategy result are derived dictionaries in the source; see the conceptual [Domain Object Model](Domain_Object_Model.md).

### Error class hierarchy

```mermaid
classDiagram
    Exception <|-- PitPulseError
    PitPulseError <|-- SessionUnavailableError
    PitPulseError <|-- DataSourceError
    PitPulseError <|-- InvalidSelectionError
    PitPulseError <|-- TelemetryUnavailableError
    PitPulseError <|-- StrategyValidationError
    PitPulseError <|-- AnalysisNotLoadedError
    class PitPulseError {
        +message
        +still_available
        +next_action
        +field
        +to_dict()
    }
```

## 6. Sequence diagrams

### 6.1 Load session and overview — UC-01 / UC-02, FR-01–03, FR-13

```mermaid
sequenceDiagram
    actor U as End User
    participant UI as React / AnalysisContext
    participant API as FastAPI routes
    participant R as SessionRepository
    participant H as Historical adapter
    participant D as Seed adapter
    participant A as Lap / stint analytics
    U->>UI: Select season, event, session and drivers
    UI->>API: POST /api/analysis/load
    API->>R: load(season, round, session)
    alt Session cached
        R-->>API: LoadResult with cached session
    else Explicit demo selection
        R->>D: Load demo session
        D-->>R: Normalized SessionData
        R-->>API: LoadResult
    else Historical session
        R->>H: Try full archive, then timing source if needed
        alt Historical retrieval succeeds
            H-->>R: Normalized SessionData
            R->>R: Cache historical session
        else DataSourceError / offline
            R->>D: Load fictional fallback
            D-->>R: Demo session
            R->>R: Attach fallback reason
        end
        R-->>API: LoadResult
    end
    API->>A: Validate selected drivers and compute overview
    alt Selection valid
        A-->>API: Summaries, laps and stints
        API-->>UI: JSON with source and availability
        UI-->>U: Overview and any fallback notice
    else Selection invalid
        API-->>UI: Readable 422 error
        UI-->>U: Correct selection
    end
```

### 6.2 Compare telemetry — UC-03–05, FR-04–06, FR-12–13

```mermaid
sequenceDiagram
    actor U as End User
    participant UI as Telemetry page
    participant API as FastAPI routes
    participant R as SessionRepository
    participant A as telemetry.py
    U->>UI: Choose two driver/lap pairs
    UI->>API: POST /api/analysis/{key}/telemetry
    API->>R: get(key)
    R-->>API: SessionData
    API->>API: Validate drivers and lap numbers
    alt Invalid selection
        API-->>UI: 422 readable validation message
    else Valid selection
        API->>R: lap_telemetry() for each selected lap
        alt Both laps have telemetry
            R-->>API: Two LapTelemetry objects
            API->>A: compare_laps()
            A-->>API: Distance grid, channels, deltas, metrics
            API-->>UI: Chart-ready result and insight
        else Telemetry unavailable
            R-->>API: TelemetryUnavailableError
            API->>A: lap_only_comparison()
            A-->>API: Available timing / sector metrics
            API-->>UI: Partial result and availability message
        end
    end
    UI-->>U: Show charts or usable partial analysis
```

### 6.3 Strategy simulation — UC-06–10, FR-07–11

```mermaid
sequenceDiagram
    actor U as End User
    participant UI as Strategy Lab / Insights
    participant API as FastAPI routes
    participant R as SessionRepository
    participant S as simulator.py
    U->>UI: Open Strategy Lab
    UI->>API: GET /api/analysis/{key}/strategy/baseline
    API->>R: get(key)
    R-->>API: SessionData
    API->>S: build_model(session, driver)
    S-->>API: DriverModel and assumptions
    API-->>UI: Actual strategy and compound options
    U->>UI: Modify pit timing / compounds
    UI->>UI: Validate plan locally
    UI->>API: POST /api/analysis/{key}/strategy/simulate
    API->>R: get(key)
    R-->>API: SessionData
    API->>S: simulate(session, StrategyRequest)
    S->>S: Fit model and validate scenario
    alt Invalid scenario
        S-->>API: StrategyValidationError
        API-->>UI: 422 readable error
    else Valid scenario
        S->>S: Simulate actual and alternative with same model
        S-->>API: Estimated delta, breakdown, warnings and explanation
        API-->>UI: Result JSON and session metadata
        UI-->>U: Show actual vs alternative estimate
    end
```

### 6.4 Export results — UC-11

```mermaid
sequenceDiagram
    actor U as End User
    participant UI as React page
    participant E as export.js
    participant B as Browser
    U->>UI: Export results
    UI->>E: downloadExport(analysis, strategy)
    E->>E: buildExport() and JSON serialization
    E->>B: Create Blob and trigger download
    B-->>U: Save JSON file
    E-->>UI: Return filename
```

No extra API request or persistence mutation is needed for the export.
