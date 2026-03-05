import networkx as nx
from src.models import CausalGraph, Node, Edge
from typing import List, Dict, Any

def build_causal_graph(nodes: List[Dict[str, Any]], edges: List[Dict[str, Any]]) -> CausalGraph:
    graph = nx.DiGraph()
    
    # Add nodes
    for node_data in nodes:
        graph.add_node(node_data['id'], **node_data)
    
    # Add edges
    for edge_data in edges:
        graph.add_edge(edge_data['from'], edge_data['to'], **edge_data)
    
    causal_graph = CausalGraph(
        id=str(uuid.uuid4()),
        dataset_id="",
        version=1,
        nodes=nodes,
        edges=edges,
        latent_confounders=[],
        discovery_algorithm="custom",
        significance_threshold=0.05,
        n_samples_used=0
    )
    
    return causal_graph
