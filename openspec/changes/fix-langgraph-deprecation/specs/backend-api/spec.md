## MODIFIED Requirements
### Requirement: Streaming Response
The API SHALL stream partial updates (agent thoughts, tool outputs) to the client.

#### Scenario: Visibility of Thought Process
- **WHEN** agents are deliberating
- **THEN** the API emits events like `{"agent": "Dr. Science", "status": "Searching PubMed..."}`

