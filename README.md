# CodeArena

Real-time competitive programming and collaborative coding arena built as a multi-module Java 21 / Spring Boot 3.4.3 / Spring Cloud 2024.0.0 monorepo.

## Architecture Overview

| Module | Type | Port | Responsibility |
| --- | --- | --- | --- |
| `common-events` | Library (`jar`) | — | Shared immutable event contracts (`SubmissionEvent`, `VerdictEvent`, `MatchFinishedEvent`) |
| `gateway-service` | Spring Cloud Gateway (WebFlux/Netty) | `8080` | Edge routing, rate limiting (reactive Redis), and API entry point |
| `room-service` | Spring Boot Web + WebSocket | `8081` | Real-time match lobbies, WebSocket sessions, and room state (Redis) |
| `judge-service` | Spring Boot Web | `8082` | Sandboxed code execution via `docker-java` and verdict publishing |
| `core-service` | Spring Boot Web + JPA | `8083` | Persistent domain data (problems, users, match history) backed by PostgreSQL & Flyway |

## Tech Stack

- **Language:** Java 21 (Virtual Threads enabled on blocking services)
- **Framework:** Spring Boot `3.4.3`, Spring Cloud `2024.0.0`
- **Messaging & State:** Redis / Reactive Redis
- **Database:** PostgreSQL with Flyway migrations
- **Sandboxing:** `docker-java` (`3.4.1`) with HttpClient5 transport
- **Testing:** JUnit 5, Testcontainers (`1.20.4`)

## Building

```bash
mvn clean test-compile
```
