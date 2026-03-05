# Causal Knowledge Fabric

The infrastructure layer that extracts why things happen from any corpus — not what happened, not correlations — actual causal chains with uncertainty bounds.

## Overview

Causal Knowledge Fabric is a system that takes any stream of events or historical dataset and automatically extracts a causal graph. It continuously refines that graph as new evidence arrives and serves causal queries at runtime.

## Architecture

The system consists of five engines:

1. **Ingestion Engine** - Normalizes any tabular or event data into the causal feature space
2. **Discovery Engine** - Runs PC algorithm + FCI to find the causal skeleton and orient edges, using LLaMA to hypothesize confounders the data alone cannot identify
3. **Estimation Engine** - Fits structural causal models — linear, additive, or neural — per edge in the discovered graph
4. **Query Engine** - Answers three query types: observational, interventional, and counterfactual
5. **Refinement Engine** - Updates the graph and models as new data arrives, detects when causal structure has shifted

## Features

- Automated causal discovery using constraint-based methods (PC + FCI)
- Structural causal model estimation
- Counterfactual query engine (do-calculus)
- Uncertainty quantification via bootstrap confidence intervals
- Continuous graph refinement as new evidence arrives
- Natural language causal question parsing
- Interactive causal graph explorer

## Stack

- Backend core: Python (FastAPI)
- Causal discovery: causal-learn library (PC + FCI algorithms)
- Causal inference: DoWhy + EconML (estimation + counterfactuals)
- Causal NNs: PyTorch (neural additive models for nonlinear edge estimation)
- Statistical: NumPy + SciPy + statsmodels (bootstrap CI, hypothesis tests)
- Graph storage: NetworkX (in-memory) + PostgreSQL (serialized graph versions)
- Feature store: PostgreSQL + Redis (normalized variable timeseries)
- Queue: Celery + Redis (async discovery + refinement jobs)
- AI: LLaMA.cpp via http://llama:8000/generate
- Graph viz: React + D3 (interactive causal graph explorer)
- Database: PostgreSQL (graphs, models, queries, results)

## API Endpoints

- `POST /api/dataset/upload` - Upload dataset
- `POST /api/graph/discover` - Discover causal graph
- `GET /api/graph/{id}` - Get causal graph
- `POST /api/query/observational` - Observational query
- `POST /api/query/interventional` - Interventional query
- `POST /api/query/counterfactual` - Counterfactual query
- `GET /api/graph/{id}/history` - Graph history
- `POST /api/graph/{id}/refine` - Refine graph with new data
- `GET /health` - Health check

## Getting Started

1. Clone the repository
2. Build Docker containers: `docker-compose build`
3. Start services: `docker-compose up`
4. Access API at http://localhost:8000

## License

MIT
