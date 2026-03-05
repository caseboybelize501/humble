import torch
import torch.nn as nn
import numpy as np
from src.models import StructuralCausalModel, SCMEdge

class AdditiveModel(nn.Module):
    def __init__(self, input_dim: int, hidden_dim: int = 64):
        super(AdditiveModel, self).__init__()
        self.network = nn.Sequential(
            nn.Linear(input_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, 1)
        )
    
    def forward(self, x):
        return self.network(x)

def fit_additive_model(edge: SCMEdge, data: np.ndarray) -> torch.nn.Module:
    # Extract X and Y from data
    x = torch.tensor(data[:, edge.from_node], dtype=torch.float32)
    y = torch.tensor(data[:, edge.to_node], dtype=torch.float32)
    
    model = AdditiveModel(1)
    optimizer = torch.optim.Adam(model.parameters(), lr=0.01)
    criterion = nn.MSELoss()
    
    # Train for 100 epochs
    for epoch in range(100):
        optimizer.zero_grad()
        output = model(x)
        loss = criterion(output.squeeze(), y)
        loss.backward()
        optimizer.step()
    
    return model
