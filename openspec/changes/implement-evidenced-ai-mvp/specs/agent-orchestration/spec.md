## ADDED Requirements
### Requirement: Multi-Agent Consilium
The system SHALL simulate a team of experts discussing the user's case.

#### Scenario: Full Plan Generation
- **WHEN** user requests a weight loss plan with specific injury context
- **THEN** Dr. Science retrieves safety protocols
- **AND** Coach generates a workout
- **AND** Nutritionist generates a meal plan
- **AND** Critic reviews the plan against Dr. Science's findings before final output

### Requirement: Safety Validation
The system MUST have a dedicated critique step that validates proposed actions against user constraints (injuries, conditions).

#### Scenario: Unsafe Activity Rejection
- **WHEN** Coach proposes "Sprinting"
- **AND** User context includes "Meniscus tear"
- **THEN** Critic rejects the proposal and requests a low-impact alternative

