"""Resource Verif and Audit Service"""
import requests

class AuditService:
    def __init__(self, inventory_url: str = "http://localhost:5001/api/resources"):
        self.inventory_url = inventory_url

    # check for critically low stock
    def check_low_stock(self, threshold: int = 5) -> list[dict]:
        response = requests.get(self.inventory_url, timeout=5)
        if response.status_code != 200:
            raise RuntimeError(f"Failed to fetch inventory, status: {response.status_code}")
        
        data = response.json()
        resources = data.get("resources", [])
        return [item for item in resources if item["quantity"] <= threshold]

    # save audit report to a file
    def save_audit_report(self, filename: str, low_stock_items: list[dict]) -> int:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"AUDIT REPORT - LOW STOCK ALERT (Total: {len(low_stock_items)})\n")
            for item in low_stock_items:
                f.write(f"[{item['id']}] {item['name']} - Qty: {item['quantity']}\n")
        return len(low_stock_items)

    # inspect and export
    def run_audit_and_export(self, filename: str, threshold: int = 5) -> int:
        low_items = self.check_low_stock(threshold=threshold)
        return self.save_audit_report(filename, low_items)