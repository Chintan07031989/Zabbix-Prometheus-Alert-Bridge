# Zabbix Prometheus Alert Bridge

A clean-room, open-source demonstration of an event-driven integration between Prometheus Alertmanager and Zabbix.

The project receives Alertmanager webhook notifications, validates their structure, and prepares them for synchronization with Zabbix through the Zabbix API.

> **Portfolio project:** all infrastructure names, data, examples, and implementation are intentionally generic and newly written. No employer-specific configuration, credentials, internal URLs, hostnames, MIBs, or proprietary code are used.

## Current status

### Phase 1 — Webhook foundation

- Flask application
- Health endpoint
- Alertmanager webhook endpoint
- Basic payload validation
- Example firing/resolved payloads
- Unit tests
- Docker container

### Planned phases

- Alert normalization
- Zabbix API client
- Idempotent host/item/trigger synchronization
- Firing/resolved lifecycle
- Metrics and structured logging
- Prometheus + Alertmanager demo stack
- Integration tests
- CI pipeline

## Architecture

```text
Prometheus
    |
    v
Alertmanager
    |
    | webhook
    v
+---------------------------+
| Zabbix Prometheus Bridge  |
|                           |
| Flask API                 |
| Payload validation        |
| Alert normalization       |
| Zabbix API client         |
+-------------+-------------+
              |
              v
           Zabbix
```

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env

python run.py
```

The application listens on:

```text
http://localhost:5000
```

Health check:

```bash
curl http://localhost:5000/health
```

## Test the webhook

```bash
curl -X POST http://localhost:5000/webhook/alertmanager   -H "Content-Type: application/json"   --data @examples/firing-alert.json
```

Expected response:

```json
{
  "received": 1,
  "status": "accepted"
}
```

## Run tests

```bash
pytest
```

## Docker

```bash
cp .env.example .env
docker compose up --build
```

## Security

Never commit:

- `.env`
- passwords
- API tokens
- private keys
- internal URLs
- production hostnames
- customer data
- proprietary configuration

The repository intentionally uses synthetic demonstration data.

## License

MIT
