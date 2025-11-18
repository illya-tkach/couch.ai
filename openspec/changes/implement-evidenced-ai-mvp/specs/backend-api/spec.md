## ADDED Requirements
### Requirement: Streaming Response
The API SHALL stream partial updates (agent thoughts, tool outputs) to the client.

#### Scenario: Visibility of Thought Process
- **WHEN** agents are deliberating
- **THEN** the API emits events like `{"agent": "Dr. Science", "status": "Searching PubMed..."}`

### Requirement: Plan Structure
The API MUST return the final plan in a structured JSON format for UI rendering.

#### Scenario: Structured Output
- **WHEN** the consensus is reached
- **THEN** the response includes a JSON object with `workout` (exercises, sets, reps) and `diet` (meals, macros)

