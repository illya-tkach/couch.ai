## MODIFIED Requirements
### Requirement: Configurable Model
The system SHALL allow the AI model to be configured via environment variables.

#### Scenario: Haiku Default
- **WHEN** no `MODEL_NAME` environment variable is set
- **THEN** the agents MUST use `claude-4-5-haiku-20251015`.

