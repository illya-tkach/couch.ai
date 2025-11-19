# Change: Use LAN IP for Mobile Connection

## Why
The mobile app is failing to connect to the backend using `localhost` (iOS) or `10.0.2.2` (Android), likely due to network environment specifics or the use of physical devices/different emulators. Using the host machine's LAN IP is the most reliable way to connect from any mobile client.

## What Changes
- Update `mobile/App.js` to use the specific LAN IP (`192.168.0.101`) instead of `localhost` or `10.0.2.2`.

## Impact
- **Specs**: `mobile-client` (Configuration update)
- **Code**: `mobile/App.js`

