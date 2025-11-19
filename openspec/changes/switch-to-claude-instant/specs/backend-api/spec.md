## MODIFIED Requirements
### Requirement: Configurable Model
The system SHALL allow the AI model to be configured via environment variables.

#### Scenario: Instant Default
- **WHEN** no `MODEL_NAME` environment variable is set
- **THEN** the agents MUST use `claude-instant-1.2`.

