## MODIFIED Requirements
### Requirement: Streaming Response
The API SHALL stream partial updates (agent thoughts, tool outputs) to the client.

#### Scenario: Complex Workflow
- **WHEN** a workflow requires many steps (e.g., >25)
- **THEN** the system MUST continue execution until completion or a higher safety limit (e.g., 100) is reached.

