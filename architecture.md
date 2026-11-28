# 🏗️ System Architecture: AI Expense Tracker

This document outlines the architecture for the AI Expense Tracker, a decoupled full-stack application.

## 📊 Architecture Diagram

```mermaid
graph TD
    %% Define styles
    classDef frontend fill:#3b82f6,stroke:#1e3a8a,stroke-width:2px,color:#fff;
    classDef backend fill:#10b981,stroke:#047857,stroke-width:2px,color:#fff;
    classDef ai fill:#8b5cf6,stroke:#5b21b6,stroke-width:2px,color:#fff;
    classDef db fill:#f59e0b,stroke:#b45309,stroke-width:2px,color:#fff;
    classDef cicd fill:#475569,stroke:#1e293b,stroke-width:2px,color:#fff;

    %% Components
    User([User]) -->|Interacts| Frontend(React / Next.js\nHosted on Vercel)
    Frontend -->|HTTPS POST /expenses\n+ JWT Token| Backend(FastAPI\nHosted on Railway)
    Backend -->|API Call| AI(Google Gemini API)
    AI -->|Returns Category| Backend
    Backend -->|SQLAlchemy| DB[(PostgreSQL\nHosted on Railway)]
    
    %% CI/CD
    GitHub[GitHub Repository] -.->|Git Push| Actions(GitHub Actions)
    Actions -.->|Runs Pytest| GitHub
    Actions -.->|Auto Deploy| Frontend
    Actions -.->|Auto Deploy| Backend

    %% Apply Styles
    class Frontend frontend;
    class Backend backend;
    class AI ai;
    class DB db;
    class Actions cicd;