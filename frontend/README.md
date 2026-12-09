# Frontend milestone

Build the single-image operator workflow in React, TypeScript and Vite. Use the [screening contract](../contracts/screening.md) and [requirements](../docs/requirements.md). The installed Node.js version at scaffold time was 24.13.0.

Start with file selection, preview, image replacement, simulated submission and a result card. Then add the original/overlay toggle, readable confidence, accessible upload and error feedback, and the ungradable and unavailable states. Use [screening-results.json](fixtures/screening-results.json) and visibly mark fixture mode. Keep the transport behind a single request function so real API responses can replace the fixtures during integration. Use public research images to exercise preview and overlay alignment.
