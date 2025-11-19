## MODIFIED Requirements
### Requirement: Configurable Model
The system SHALL allow the AI model to be configured via environment variables.

#### Scenario: Haiku Alias
- **WHEN** no `MODEL_NAME` environment variable is set
- **THEN** the agents MUST use `claude-haiku-4-5`.

