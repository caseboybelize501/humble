from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import uuid

class Node(BaseModel):
    id: str
    variable_name: str
    variable_type: str  # continuous | binary | categorical
    description: str = ""
    domain_min: Optional[float] = None
    domain_max: Optional[float] = None


class Edge(BaseModel):
    from_node: str
    to_node: str
    edge_type: str  # directed | bidirected | uncertain
    strength: float  # 0-1
    confidence: float  # 0-1
    mechanism: str = ""
    estimated_function: str  # linear | additive | neural


class LatentConfounder(BaseModel):
    affects_nodes: List[str]
    hypothesized_as: str
    introduced_by: str  # pc | fci | llama_hypothesis


class CausalGraph(BaseModel):
    id: str = str(uuid.uuid4())
    dataset_id: str
    version: int = 1
    nodes: List[Node]
    edges: List[Edge]
    latent_confounders: List[LatentConfounder] = []
    discovery_algorithm: str  # pc | fci
    significance_threshold: float = 0.05
    n_samples_used: int = 0
    created_at: str = "2024-01-01T00:00:00Z"


class SCMEdge(BaseModel):
    from_node: str
    to_node: str
    function_type: str  # linear | additive
    parameters: Dict[str, Any]


class StructuralCausalModel(BaseModel):
    id: str = str(uuid.uuid4())
    graph_id: str
    edges: List[SCMEdge]
    noise_distributions: Dict[str, Dict[str, Any]]


class Dataset(BaseModel):
    id: str = str(uuid.uuid4())
    name: str
    data: list
    created_at: str = "2024-01-01T00:00:00Z"


class QueryResult(BaseModel):
    query_type: str  # observational | interventional | counterfactual
    result: float
    confidence_interval: tuple
    attribution: Optional[List[Dict[str, Any]]] = None
    explanation: str = ""
