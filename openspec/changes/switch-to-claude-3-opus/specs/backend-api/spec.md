## MODIFIED Requirements
### Requirement: Configurable Model
The system SHALL allow the AI model to be configured via environment variables.

#### Scenario: Default Model
- **WHEN** no `MODEL_NAME` environment variable is set
- **THEN** the agents MUST use `claude-3-opus-20240229` (or another valid model).

