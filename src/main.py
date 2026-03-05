from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uuid
from src.ingestion.data_normalizer import normalize_data
from src.discovery.pc_algorithm import run_pc_algorithm
from src.discovery.fci_algorithm import run_fci_algorithm
from src.estimation.linear_estimator import fit_linear_model
from src.query.observational_engine import query_observational
from src.query.interventional_engine import query_interventional
from src.query.counterfactual_engine import query_counterfactual
from src.refinement.incremental_updater import update_graph_incrementally
from src.models import Dataset, CausalGraph, QueryResult

class DatasetUploadRequest(BaseModel):
    data: list
    name: str

class GraphDiscoveryRequest(BaseModel):
    dataset_id: str
    algorithm: str = "pc"
    threshold: float = 0.05

class QueryRequest(BaseModel):
    query_type: str
    target_variable: str
    conditioning_variables: list = []
    intervention_variable: str = None
    intervention_value: any = None
    counterfactual_value: any = None
    observed_values: list = None

app = FastAPI(title="Causal Knowledge Fabric API")

@app.post("/api/dataset/upload")
def upload_dataset(request: DatasetUploadRequest):
    dataset_id = str(uuid.uuid4())
    normalized_data = normalize_data(request.data)
    dataset = Dataset(id=dataset_id, name=request.name, data=normalized_data)
    return {"dataset_id": dataset.id}

@app.post("/api/graph/discover")
def discover_graph(request: GraphDiscoveryRequest):
    job_id = str(uuid.uuid4())
    if request.algorithm == "pc":
        graph = run_pc_algorithm(request.dataset_id, request.threshold)
    elif request.algorithm == "fci":
        graph = run_fci_algorithm(request.dataset_id, request.threshold)
    else:
        raise HTTPException(status_code=400, detail="Invalid algorithm")
    return {"job_id": job_id}

@app.get("/api/graph/{graph_id}")
def get_graph(graph_id: str):
    # Placeholder for actual graph retrieval logic
    return {"graph_id": graph_id, "status": "not implemented"}

@app.post("/api/query/observational")
def query_observational_endpoint(request: QueryRequest):
    result = query_observational(request)
    return result

@app.post("/api/query/interventional")
def query_interventional_endpoint(request: QueryRequest):
    result = query_interventional(request)
    return result

@app.post("/api/query/counterfactual")
def query_counterfactual_endpoint(request: QueryRequest):
    result = query_counterfactual(request)
    return result

@app.get("/api/graph/{graph_id}/history")
def get_graph_history(graph_id: str):
    # Placeholder for actual history retrieval logic
    return {"graph_id": graph_id, "history": []}

@app.post("/api/graph/{graph_id}/refine")
def refine_graph(graph_id: str):
    update_graph_incrementally(graph_id)
    return {"status": "updated"}

@app.get("/health")
def health_check():
    return {
        "graphs_active": 0,
        "queue_depth": 0,
        "last_refinement": "2024-01-01T00:00:00Z"
    }
