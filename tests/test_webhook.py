from app import create_app

def test_webhook_accepts_alertmanager_payload():
    client = create_app().test_client()

    payload = {
        "alerts": [
            {
                "status": "firing",
                "labels": {
                    "alertname": "DemoHighCPU",
                    "severity": "warning"
                }
            }
        ]
    }

    response = client.post("/webhook/alertmanager", json=payload)

    assert response.status_code == 202
    assert response.get_json()["received"] == 1


def test_webhook_rejects_invalid_payload():
    client = create_app().test_client()

    response = client.post(
        "/webhook/alertmanager",
        json={"alerts": "not-an-array"}
    )

    assert response.status_code == 400
