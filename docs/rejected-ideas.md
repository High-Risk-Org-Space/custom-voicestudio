# Rejected Ideas

Ideas below were intentionally rejected so future agents do not re-propose them.

- 2026-12-19 | Lowercase GHCR repository owner in docker-models workflow | Why: Docker images are built and pulled from GitHub Releases, not GHCR (GHCR's free quota does not fit private repos).
- 2026-12-19 | Run fast offline Python contract and unit tests in CI | Why: Generic "add CI / unit tests" proposals without workflow context are out of scope (private repos avoid metered GitHub Actions minutes).
