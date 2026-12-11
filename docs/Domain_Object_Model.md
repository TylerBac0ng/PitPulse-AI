# PitPulse AI — Domain Object Model

BA deliverable | Based on SRS and `backend/app/data/models.py`, `analytics/stints.py`, `strategy/simulator.py` at commit `b7e0b4b926215fb27af804a07b79360b5a2c0d5d`.

This conceptual domain model uses the application's normalized objects rather than proposing a relational database that the current MVP does not use. The associations represent logical ownership and business relationships; not every association is stored as a nested Python object.

```mermaid
classDiagram
    direction TB
    class Season {
        +seasonId
    }
    class Event {
        +round
        +name
        +circuit
        +date
    }
    class Session {
        +key
        +sessionType
        +totalLaps
        +source
        +isDemo
    }
    class DriverEntry {
        +code
        +name
        +team
        +grid
        +position
    }
    class Lap {
        +lapNumber
        +lapTimeSeconds
        +sectorTimes
        +compound
        +tyreLife
        +pitIn
        +pitOut
    }
    class LapTelemetry {
        +distanceMeters[]
        +speed[]
        +throttle[]
        +brake[]
        +rpm[]
        +gear[]
        +elapsedSeconds[]
    }
    class Stint {
        +stintNumber
        +startLap
        +endLap
        +compound
        +degradationTrend
    }
    class PitStop {
        +lap
        +stopNumber
        +durationSeconds
    }
    class StrategyScenario {
        +pitLaps[]
        +compounds[]
        +strategyType
    }
    class StrategyResult {
        +estimatedTimeDelta
        +estimatedRaceTime
        +warnings
        +explanation
    }
    class Availability {
        +lapTimes
        +sectors
        +compounds
        +telemetry
        +positions
    }
    Season "1" --> "0..*" Event : includes
    Event "1" --> "0..*" Session : offers
    Session "1" *-- "0..*" DriverEntry : participants
    Session "1" *-- "1" Availability : describes
    DriverEntry "1" --> "0..*" Lap : records
    DriverEntry "1" --> "0..*" Stint : derives
    DriverEntry "1" --> "0..*" PitStop : makes
    Stint "0..1" --> "1..*" Lap : groups known laps
    Lap "1" --> "0..1" LapTelemetry : may have
    PitStop "0..*" --> "1" Lap : occurs on
    DriverEntry "1" --> "0..*" StrategyScenario : analyzed for
    StrategyScenario "1" --> "0..1" StrategyResult : yields
```

## Mapping to the implementation

| Domain concept | Implementation |
|---|---|
| Season / Event | Season string and `EventInfo`; round identifies an event within a season |
| Session | `SessionData` with key `season-round-session`, drivers, laps, pit stops and availability |
| DriverEntry | `DriverInfo` scoped to the selected session; code links to laps and stops |
| Lap / PitStop | `Lap`, `PitStop` normalized Pydantic objects |
| LapTelemetry | `LapTelemetry` containing sampled arrays for one lap, retrieved separately when requested |
| Stint | Derived dictionaries from `build_stints()`; not a stored ORM class |
| StrategyScenario | `SimulateRequest` mapped to `StrategyRequest`; session supplied by API path |
| StrategyResult | Dictionary returned by `simulate()`; retained in frontend analysis state |
| Availability | `Availability`; flags express which source data exists |

## Domain rules

- Historical session key identifies the selected session. A driver code and lap number identify a lap within it.
- Missing telemetry, compound, sector or timing fields remain unavailable; do not invent historical observations.
- Stints are derived from recorded lap/stint data. Tire age and degradation may be missing or estimated.
- A valid alternative strategy has chronologically ordered pit laps, valid bounds, and compatible compound selections when known. Undercut/overcut labels represent earlier/later timing relative to the actual first stop in this MVP, not a simulation of rival position.
- A result belongs to the scenario and is an estimate; it does not modify source records. Demo data is fictional and must be labeled.

**Persistence:** normalized historical sessions are cached in memory and JSON; a database or ER schema is not required for the current implementation.
