from src.models import StructuralCausalModel, SCMEdge
import numpy as np

def build_scm(graph, data):
    scm = StructuralCausalModel(
        id=str(uuid.uuid4()),
        graph_id=graph.id,
        edges=[],
        noise_distributions={}
    )
    
    for edge in graph.edges:
        if edge.estimated_function == "linear":
            coef = fit_linear_model(edge, data)
            scm.edges.append(SCMEdge(
                from_node=edge.from,
                to_node=edge.to,
                function_type="linear",
                parameters={"slope": coef}
            ))
        elif edge.estimated_function == "additive":
            model = fit_additive_model(edge, data)
            scm.edges.append(SCMEdge(
                from_node=edge.from,
                to_node=edge.to,
                function_type="additive",
                parameters={"model": model}
            ))
    
    return scm
