# Wireshark — Lab Traffic Analysis

1. Start a local service on a lab VM, for example:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

2. Open Wireshark and select the loopback interface (`lo`) for this local-only example.
3. Start capture.
4. In another terminal, request the local page:

```bash
curl http://127.0.0.1:8000
```

5. Stop capture and use display filter:

```text
tcp.port == 8000
```

6. Inspect TCP handshake packets and HTTP request/response metadata.
7. Save a sanitized screenshot in `evidence/`.

Note: HTTP content is not encrypted. Do not capture other users' traffic.
