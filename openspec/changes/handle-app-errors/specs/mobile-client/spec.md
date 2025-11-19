## ADDED Requirements
### Requirement: Error Feedback
The mobile client SHALL display error messages received from the backend.

#### Scenario: Backend Error
- **WHEN** the backend sends a message of type `error`
- **THEN** the app MUST display the error content to the user.

