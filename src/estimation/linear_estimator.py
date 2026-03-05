import numpy as np
from sklearn.linear_model import LinearRegression
from src.models import StructuralCausalModel, SCMEdge

def fit_linear_model(edge: SCMEdge, data: np.ndarray) -> float:
    # Extract X and Y from data
    x = data[:, edge.from_node]
    y = data[:, edge.to_node]
    
    # Fit linear model
    model = LinearRegression()
    model.fit(x.reshape(-1, 1), y)
    
    return model.coef_[0]  # Return slope coefficient
