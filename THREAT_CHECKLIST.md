# Security and threat checklist

| Threat / risk | Mitigation in this project | Remaining consideration |
|---|---|---|
| Secret committed to Git | `.env` ignored; `.env.example` contains placeholder only | Rotate any secret accidentally exposed |
| Unauthorised task access | API key required on task routes | Use a managed identity provider for production |
| SQL injection | Parameterised SQL queries | Keep all future queries parameterised |
| Oversized or blank input | Pydantic and service validation | Add rate limits at deployment boundary |
| Excessive database permissions | Service uses a single local SQLite file | Restrict file and host permissions in deployment |
| Sensitive data in logs | No task content logging | Review logs before adding diagnostics |
| Dependency vulnerabilities | Pin/upgrade dependencies deliberately | Add automated dependency scanning before production |

## Least-privilege notes
The sample uses one application database file and does not expose arbitrary SQL or filesystem paths through the API. Production deployment should use a dedicated service identity with only required database/file permissions.
