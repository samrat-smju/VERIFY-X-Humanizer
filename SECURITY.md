# Security notes

Uploads are processed in memory in this starter and not persisted. Do not expose this app publicly without authentication, rate limits, reverse-proxy upload limits, malware scanning, secure deployment settings, user deletion controls, and a retention policy. Keep API credentials in environment variables or a secret manager. Do not send confidential manuscripts to third-party model providers without user consent and suitable data-processing terms. DOI lookups send DOI queries to Crossref.
