"""Unit tests with mocking for isolated verification"""
import unittest
from unittest.mock import patch, mock_open, MagicMock
import requests
from audit_service import AuditService

class TestAuditServiceWithMocks(unittest.TestCase):
    def setUp(self):
        self.service = AuditService(inventory_url="http://fake-inventory-service/api/resources")

    @patch("requests.get")
    def test_check_low_stock_success(self, mock_get):
        # fake response from inventory service
        fake_response = MagicMock()
        fake_response.status_code = 200
        fake_response.json.return_value = {
            "resources": [
                {"id": "RES-01", "name": "Monitors", "quantity": 3},  # low stock
                {"id": "RES-02", "name": "Keyboards", "quantity": 20}, # normal
                {"id": "RES-03", "name": "Cables", "quantity": 1},     # low stock
            ]
        }
        mock_get.return_value = fake_response

        low_stock = self.service.check_low_stock(threshold=5)

        mock_get.assert_called_once_with("http://fake-inventory-service/api/resources", timeout=5)
        self.assertEqual(len(low_stock), 2)
        self.assertEqual(low_stock[0]["id"], "RES-01")
        self.assertEqual(low_stock[1]["id"], "RES-03")

    # network failure sim
    @patch("requests.get")
    def test_check_low_stock_network_failure(self, mock_get):
        # simulate a network timeout
        mock_get.side_effect = requests.exceptions.ConnectionError("Service Unavailable")

        with self.assertRaises(requests.exceptions.ConnectionError):
            self.service.check_low_stock(threshold=5)

    # HTTP error status 500 raises RuntimeError
    @patch("requests.get")
    def test_check_low_stock_server_error(self, mock_get):
        fake_response = MagicMock()
        fake_response.status_code = 500
        mock_get.return_value = fake_response

        with self.assertRaises(RuntimeError):
            self.service.check_low_stock()

    # isolate file writing
    def test_save_audit_report_mock_file(self):
        fake_items = [
            {"id": "RES-01", "name": "Monitors", "quantity": 3}
        ]
        m_open = mock_open()

        with patch("builtins.open", m_open):
            saved_count = self.service.save_audit_report("report.txt", fake_items)

        # verify open was called with correct args
        m_open.assert_called_once_with("report.txt", "w", encoding="utf-8")
        self.assertEqual(saved_count, 1)

        # verify write operations occurred
        handle = m_open()
        self.assertTrue(handle.write.called)

    # full workflow isolating both network and file operations
    @patch("builtins.open", new_callable=mock_open)
    @patch("requests.get")
    def test_run_audit_and_export_full_mock(self, mock_get, mock_file):
        fake_response = MagicMock()
        fake_response.status_code = 200
        fake_response.json.return_value = {
            "resources": [{"id": "RES-A", "name": "Test Item", "quantity": 2}]
        }
        mock_get.return_value = fake_response

        result = self.service.run_audit_and_export("audit.txt", threshold=5)

        self.assertEqual(result, 1)
        mock_get.assert_called_once()
        mock_file.assert_called_once_with("audit.txt", "w", encoding="utf-8")

if __name__ == "__main__":
    unittest.main()