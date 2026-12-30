# Changelog

## 1.0.0 – initial Emby port (test version)

- Independent domain, services, storage, resources, cards and translations.
- Canonical Emby REST, user library endpoints, token authentication and server product check.
- Numeric item IDs across services, proxies, media browser and frontend.
- Emby web links, remote commands, WebSocket paths and native chapter-marker conversion.
- Retained upstream configuration, entity, card, action and blueprint interfaces.
- Storage-capacity sensors return unknown because an equivalent documented API is missing.
- 12 offline adapter tests and Python/JavaScript syntax checks passed.
- Initial live test by the repository owner succeeded; full HA, frontend and Emby compatibility remain unverified.

Upstream history: [UPSTREAM_CHANGELOG.md](UPSTREAM_CHANGELOG.md).
