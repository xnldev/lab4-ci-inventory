class Resource:
    def __init__(self, resource_id: str, name: str, category: str, quantity: int, unit_price: float):
        if quantity < 0:
            raise ValueError("quantity cannot be negative")
        if unit_price < 0:
            raise ValueError("unit price cannot be negative")
        
        self.resource_id = resource_id
        self.name = name
        self.category = category
        self.quantity = quantity
        self.unit_price = unit_price

    def total_price(self) -> float:
        return self.quantity * self.unit_price


class OrganizationInventory:
    def __init__(self, organization_name: str):
        self.organization_name = organization_name
        self.resources: dict[str, Resource] = {}

    # add new resource
    def add_resource(self, resource_id: str, name: str, category: str, quantity: int, unit_price: float) -> Resource:
        if resource_id in self.resources:
            raise ValueError(f"resource with ID '{resource_id}' already exists")
        
        res = Resource(resource_id, name, category, quantity, unit_price)
        self.resources[resource_id] = res
        return res

    # update stock quantity
    def update_quantity(self, resource_id: str, delta: int) -> int:
        if resource_id not in self.resources:
            raise KeyError(f"resource '{resource_id}' not found")
        
        current = self.resources[resource_id]
        if current.quantity + delta < 0:
            raise ValueError(f"шnsufficient stock for resource '{resource_id}'")
        
        current.quantity += delta
        return current.quantity

    # calc total inv value
    def calculate_total_value(self) -> float:
        return sum(res.total_price() for res in self.resources.values())

    # filter resources by category
    def get_by_category(self, category: str) -> list[Resource]:
        return [res for res in self.resources.values() if res.category.lower() == category.lower()]

    # remove resource
    def decommission_resource(self, resource_id: str) -> Resource:
        if resource_id not in self.resources:
            raise KeyError(f"Resource '{resource_id}' not found")
        return self.resources.pop(resource_id)