from monitoring.metrics import collect_metrics
from monitoring.alerts import generate_alert

def test_monitoring():

    metrics = collect_metrics()

    assert "accuracy" in metrics

    alerts = generate_alert(metrics)

    assert isinstance(alerts, list)

if __name__ == "__main__":

    test_monitoring()

    print("Monitoring tests passed")