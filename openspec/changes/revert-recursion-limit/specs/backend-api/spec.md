## MODIFIED Requirements
### Requirement: Streaming Response
The API SHALL stream partial updates (agent thoughts, tool outputs) to the client.

#### Scenario: Complex Workflow
- **WHEN** a workflow requires many steps
- **THEN** the system SHALL adhere to the default safety limit (25) to prevent infinite loops.

