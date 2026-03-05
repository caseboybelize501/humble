import React, { useState } from 'react';

const QueryConsole = () => {
  const [queryType, setQueryType] = useState('observational');
  const [targetVariable, setTargetVariable] = useState('');
  const [conditioningVariables, setConditioningVariables] = useState([]);
  const [result, setResult] = useState(null);
  
  const handleAddConditioning = () => {
    setConditioningVariables([...conditioningVariables, { variable: '', value: '' }]);
  };
  
  const handleRemoveConditioning = (index) => {
    const newVars = [...conditioningVariables];
    newVars.splice(index, 1);
    setConditioningVariables(newVars);
  };
  
  const handleSubmit = async () => {
    const payload = {
      query_type: queryType,
      target_variable: targetVariable,
      conditioning_variables: conditioningVariables.filter(v => v.variable && v.value)
    };
    
    try {
      const response = await fetch(`/api/query/${queryType}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      });
      
      const data = await response.json();
      setResult(data);
    } catch (error) {
      console.error('Error:', error);
    }
  };
  
  return (
    <div>
      <h2>Causal Query Console</h2>
      
      <div>
        <label>Query Type:</label>
        <select value={queryType} onChange={(e) => setQueryType(e.target.value)}>
          <option value="observational">Observational</option>
          <option value="interventional">Interventional</option>
          <option value="counterfactual">Counterfactual</option>
        </select>
      </div>
      
      <div>
        <label>Target Variable:</label>
        <input type="text" value={targetVariable} onChange={(e) => setTargetVariable(e.target.value)} />
      </div>
      
      <div>
        <h3>Conditioning Variables:</h3>
        {conditioningVariables.map((var, index) => (
          <div key={index}>
            <input type="text" placeholder="Variable" value={var.variable} onChange={(e) => {
              const newVars = [...conditioningVariables];
              newVars[index].variable = e.target.value;
              setConditioningVariables(newVars);
            }} />
            <input type="text" placeholder="Value" value={var.value} onChange={(e) => {
              const newVars = [...conditioningVariables];
              newVars[index].value = e.target.value;
              setConditioningVariables(newVars);
            }} />
            <button onClick={() => handleRemoveConditioning(index)}>Remove</button>
          </div>
        ))}
        <button onClick={handleAddConditioning}>Add Variable</button>
      </div>
      
      <button onClick={handleSubmit}>Run Query</button>
      
      {result && (
        <div>
          <h3>Result:</h3>
          <p>{JSON.stringify(result, null, 2)}</p>
        </div>
      )}
    </div>
  );
};

export default QueryConsole;
