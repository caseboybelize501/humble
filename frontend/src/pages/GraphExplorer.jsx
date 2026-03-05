import React, { useState, useEffect } from 'react';
import { Graphviz } from 'react-graphviz';

const GraphExplorer = () => {
  const [graphData, setGraphData] = useState(null);
  
  useEffect(() => {
    // Fetch graph data from API
    fetch('/api/graph/123')
      .then(response => response.json())
      .then(data => setGraphData(data));
  }, []);
  
  if (!graphData) return <div>Loading...</div>;
  
  const dot = `digraph G {
    ${graphData.nodes.map(node => `"${node.id}" [label="${node.variable_name}"]`).join('\n')}
    ${graphData.edges.map(edge => `"${edge.from_node}" -> "${edge.to_node}"`).join('\n')}
  }`;
  
  return (
    <div>
      <h2>Causal Graph Explorer</h2>
      <Graphviz dot={dot} />
      <div>
        <h3>Nodes:</h3>
        <ul>
          {graphData.nodes.map(node => (
            <li key={node.id}>{node.variable_name} ({node.variable_type})</li>
          ))}
        </ul>
        
        <h3>Edges:</h3>
        <ul>
          {graphData.edges.map(edge => (
            <li key={`${edge.from_node}-${edge.to_node}`}>
              {edge.from_node} -> {edge.to_node} (strength: {edge.strength})
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
};

export default GraphExplorer;
