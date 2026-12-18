
import unittest
import main


class TestSecurityLogAnalyzer(unittest.TestCase):

    def setUp(self):
        main.events = []

    def add_failed_logins(self, ip, count=5):
        for i in range(count):
            main.events.append({
                "type": "FAILED_LOGIN",
                "username": "admin",
                "ip": ip,
                "timestamp": f"2026-12-18T10:10:{12 + i * 10:02d}",
                "message": "Test failed login"
            })

    def test_critical_alert(self):
        ip = "192.168.1.50"
        self.add_failed_logins(ip)

        main.events.append({
            "type": "SUCCESSFUL_LOGIN",
            "username": "admin",
            "ip": ip,
            "timestamp": "2026-12-18T10:11:30",
            "message": "Test successful login"
        })

        alerts = main.detect_threats()

        self.assertEqual(len(alerts), 1)
        self.assertEqual(alerts[0]["severity"], "CRITICAL")

    def test_high_alert(self):
        self.add_failed_logins("10.0.0.99")

        alerts = main.detect_threats()

        self.assertEqual(len(alerts), 1)
        self.assertEqual(alerts[0]["severity"], "HIGH")

    def test_no_alert_below_threshold(self):
        self.add_failed_logins("10.0.0.25", count=3)

        alerts = main.detect_threats()

        self.assertEqual(len(alerts), 0)


if __name__ == "__main__":
    unittest.main()
