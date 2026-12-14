# Burp Suite Community — Local Web Testing

1. Start an intentionally vulnerable training application locally (for example, OWASP Juice Shop in a local Docker environment).
2. Open Burp Suite Community Edition.
3. Use its built-in browser or configure a browser proxy to `127.0.0.1:8080`.
4. Browse only the local training application.
5. In Proxy → HTTP history, inspect requests and responses.
6. Record the HTTP method, path, status code, and security-relevant headers.
7. Do not alter requests against real services or test accounts you do not own.
8. Save sanitized screenshots in `evidence/`.

Suggested observation: identify whether the local application sets common security headers. Do not claim a vulnerability solely because a header is absent; explain impact and context.
