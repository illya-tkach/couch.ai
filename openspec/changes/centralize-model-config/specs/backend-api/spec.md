## ADDED Requirements
### Requirement: Configurable Model
The system SHALL allow the AI model to be configured via environment variables.

#### Scenario: Switch Model
- **WHEN** the `MODEL_NAME` environment variable is set
- **THEN** the agents MUST use the specified model.

