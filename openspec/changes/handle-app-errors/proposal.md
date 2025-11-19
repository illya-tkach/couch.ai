# Change: Handle App Errors

## Why
Currently, if the backend sends an error (like "Invalid API Key"), the mobile app receives it but does not display it to the user, leading to a "nothing happens" experience.

## What Changes
- Update `mobile/App.js` to handle `type: "error"` WebSocket messages.
- Display these errors as chat bubbles or alerts.

## Impact
- **Specs**: `mobile-client` (Error handling requirements)
- **Code**: `mobile/App.js`

