# Security notes

- Uploads are read in memory and are not persisted by this starter.
- Do not expose this service publicly without authentication, reverse-proxy limits, request throttling, malware scanning, secure deployment configuration, and a documented retention/deletion policy.
- Keep provider credentials in environment variables or a secret manager. Never commit .env files or API keys.
- Avoid sending confidential manuscripts to third-party model APIs without informed user consent and a suitable data-processing agreement.
- Crossref lookups send DOI queries to the public Crossref API.
