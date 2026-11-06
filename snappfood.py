from decimal import Decimal
class Driver:
VALID_CATEGORIES = {"BIKE", "VAN", "TRUCK"}
def __init__(self, username, position, service_category):
    self._validate_username(username)
    self._validate_position(position)
    self._validate_category(service_category)
    self._username = username
    self._position = position
    self._service_category = service_category
    self._credit = Decimal("0")
    self._status = "FREE"
    self._current_order = None
def _validate_username(username):
    if not isinstance(username, str):
        raise TypeError("username must be str")
    if (
        not username
        or len(username) > 25
        or not username.isascii()
        or not username.isalnum()
    )
        raise ValueError("invalid username")
def _validate_position(position):
    if not isinstance(position, tuple):
        raise TypeError("position must be a tuple")
    if len(position) != 2:
        raise ValueError("position must contain exactly two coordinates")
    if any(type(value) is not int for value in position):
        raise TypeError("coordinates must be integers")
def _validate_category(cls, category):
    if not isinstance(category, str):
        raise TypeError("service_category must be str")
    if category not in cls.VALID_CATEGORIES:
        raise ValueError("invalid service category")
def username(self):
    return self._username
def position(self):
    return self._position
def service_category(self):
    return self._service_category
def credit(self):
    return self._credit
def status(self):
    return self._status
def current_order(self):
    return self._current_order
def is_available(self):
    return self._status == "FREE"
def _set_position(self, position):
    self._validate_position(position)
    self._position = position
def _assign_order(self, order):
    self._current_order = order
    self._status = "BUSY"
def _finish_order(self):
    self._current_order = None
    self._status = "FREE"
def _add_credit(self, amount):
    if not isinstance(amount, Decimal):
        raise TypeError("credit amount must be Decimal")
    self._credit += amount
class Order:
VALID_CATEGORIES = {"BIKE", "VAN", "TRUCK"}
VALID_STATUSES = {"PENDING", "ARRIVED", "PICKUP", "DELIVERED"}
def __init__(
    self,
    order_id,
    service_category,
    starting_position,
    finishing_position,
    cost
)
    if type(order_id) is not int:
        raise TypeError("order_id must be int")
    if order_id <= 0:
        raise ValueError("order_id must be positive")
    Driver._validate_category(service_category)
    Driver._validate_position(starting_position)
    Driver._validate_position(finishing_position)
    if not isinstance(cost, Decimal):
        raise TypeError("cost must be Decimal")
    if cost <= 0:
        raise ValueError("cost must be positive")
    self._order_id = order_id
    self._service_category = service_category
    self._starting_position = starting_position
    self._finishing_position = finishing_position
    self._cost = cost
    self._status = "PENDING"
    self._assigned_driver = None
def order_id(self):
    return self._order_id
def service_category(self):
    return self._service_category
def starting_position(self):
    return self._starting_position
def finishing_position(self):
    return self._finishing_position
def cost(self):
    return self._cost
def status(self):
    return self._status
def assigned_driver(self):
    return self._assigned_driver
def is_pending(self):
    return self._status == "PENDING"
def _assign_to(self, driver):
    self._assigned_driver = driver
    self._status = "ARRIVED"

def _set_status(self, status):
    if status not in self.VALID_STATUSES:
        raise ValueError("invalid order status")

    self._status = status
class DeliverySystem:
VALID_DRIVER_STATUSES = {"FREE", "BUSY"}
VALID_ORDER_STATUSES = {"PENDING", "ARRIVED", "PICKUP", "DELIVERED"}
def __init__(
    self,
    order_id,
    service_category,
    starting_position,
    finishing_position,
    cost
)
    if type(order_id) is not int:
        raise TypeError("order_id must be int")
    if order_id <= 0:
        raise ValueError("order_id must be positive")
    Driver._validate_category(service_category)
    Driver._validate_position(starting_position)
    Driver._validate_position(finishing_position)
    if not isinstance(cost, Decimal):
        raise TypeError("cost must be Decimal")
    if cost <= 0:
        raise ValueError("cost must be positive")
    self._order_id = order_id
    self._service_category = service_category
    self._starting_position = starting_position
    self._finishing_position = finishing_position
    self._cost = cost
    self._status = "PENDING"
    self._assigned_driver = None
def order_id(self):
    return self._order_id
def service_category(self):
    return self._service_category
def starting_position(self):
    return self._starting_position
def finishing_position(self):
    return self._finishing_position
def cost(self):
    return self._cost
def status(self):
    return self._status
def assigned_driver(self):
    return self._assigned_driver
def is_pending(self):
    return self._status == "PENDING"
def _assign_to(self, driver):
    self._assigned_driver = driver
    self._status = "ARRIVED"
def _set_status(self, status):
    if status not in self.VALID_STATUSES:
        raise ValueError("invalid order status")
    self._status = status
def __init__(self):
    self._drivers = {}
    self._orders = {}
    self._company_credit = Decimal("0")
    self._next_order_id = 1
def _manhattan_distance(point_a, point_b):
    Driver._validate_position(point_a)
    Driver._validate_position(point_b)
    return (
        abs(point_a[0] - point_b[0])
        + abs(point_a[1] - point_b[1])
    )
def company_credit(self):
    return self._company_credit
def total_drivers(self):
    return len(self._drivers)
def add_driver(self, username, position, service_category):
    Driver._validate_username(username)
    Driver._validate_position(position)
    Driver._validate_category(service_category)
    if username in self._drivers:
        return False
    self._drivers[username] = Driver(
        username,
        position,
        service_category
    )
    return True
def create_order(
    self,
    service_category,
    starting_position,
    finishing_position
)
    Driver._validate_category(service_category)
    Driver._validate_position(starting_position)
    Driver._validate_position(finishing_position)
    if starting_position == finishing_position:
        return None
    pending_count = sum(
        1
        for order in self._orders.values()
        if order.is_pending()
        and order.service_category == service_category
    )
    k = pending_count + 1
    distance = self._manhattan_distance(
        starting_position,
        finishing_position
    )
    cost = Decimal(100) * Decimal(k + distance)
    order_id = self._next_order_id
    self._orders[order_id] = Order(
        order_id,
        service_category,
        starting_position,
        finishing_position,
        cost
    )
    self._next_order_id += 1
    return order_id
def assign_next_order(self, username):
    Driver._validate_username(username)
    if username not in self._drivers:
        raise KeyError(username)
    driver = self._drivers[username]
    if not driver.is_available():
        raise RuntimeError("driver is already busy")
    candidates = [
        order
        for order in self._orders.values()
        if order.is_pending()
        and order.service_category == driver.service_category
    ]
    if not candidates:
        return None
    selected_order = min(
        candidates,
        key=lambda order: self._manhattan_distance(
            driver.position,
            order.starting_position
        )
    )
    selected_order._assign_to(driver)
    driver._assign_order(selected_order)
    return selected_order.order_id
def update_order_status(self, username, order_id, new_status):
    Driver._validate_username(username)
    if type(order_id) is not int:
        raise TypeError("order_id must be int")
    if order_id <= 0:
        raise ValueError("order_id must be positive")
    if not isinstance(new_status, str):
        raise TypeError("new_status must be str")
    if new_status not in self.VALID_ORDER_STATUSES:
        raise ValueError("invalid status")
    if username not in self._drivers:
        raise KeyError(username)
    driver = self._drivers[username]
    order = self._orders.get(order_id)
    if order is None or order.assigned_driver is not driver:
        return False
    next_status = {
        "ARRIVED": "PICKUP",
        "PICKUP": "DELIVERED"
    }
    if next_status.get(order.status) != new_status:
        return False
    if new_status == "PICKUP":
        order._set_status("PICKUP")
        driver._set_position(order.starting_position)
        return True
    driver_share = order.cost * Decimal("0.8")
    company_share = order.cost * Decimal("0.2")
    order._set_status("DELIVERED")
    driver._set_position(order.finishing_position)
    driver._add_credit(driver_share)
    self._company_credit += company_share
    driver._finish_order()
    return True
def get_driver(self, username):
    Driver._validate_username(username)
    driver = self._drivers.get(username)
    if driver is None:
        return None
    return (
        driver.status,
        driver.position,
driver.credit
    )
def get_order(self, order_id):
    if type(order_id) is not int:
        raise TypeError("order_id must be int")
    if order_id <= 0:
        raise ValueError("order_id must be positive")
    order = self._orders.get(order_id)
    if order is None:
        return None
    driver_username = (
        order.assigned_driver.username
        if order.assigned_driver is not None
        else None
    )
    return (
        order.status,
        driver_username,
        order.cost
    )
def get_order_list(self, status):
    if not isinstance(status, str):
        raise TypeError("status must be str")
    if status not in self.VALID_ORDER_STATUSES:
        raise ValueError("invalid order status")
    return [
        order.order_id
        for order in self._orders.values()
        if order.status == status
    ]
def get_driver_list(self, status):
    if not isinstance(status, str):
        raise TypeError("status must be str")
    if status not in self.VALID_DRIVER_STATUSES:
        raise ValueError("invalid driver status")
    return [
        driver.username
        for driver in self._drivers.values()
        if driver.status == status
    ]
def get_near_drivers(self, position, count):
    Driver._validate_position(position)
    if type(count) is not int:
        raise TypeError("count must be int")
    if count < 0:
        raise ValueError("count must be nonnegative")
    free_drivers = [
        driver
        for driver in self._drivers.values()
        if driver.is_available()
    ]
    free_drivers.sort(
        key=lambda driver: self._manhattan_distance(
            position,
            driver.position
        )
    )
    return [
        driver.username
        for driver in free_drivers[:count]
    ]
def count_orders(self, position, distance, endpoint):
    Driver._validate_position(position)
    if type(distance) is not int:
        raise TypeError("distance must be int")
    if distance < 0:
        raise ValueError("distance must be nonnegative")
    if endpoint not in {"START", "FINISH"}:
        raise ValueError("endpoint must be START or FINISH")
    position_attribute = (
        "starting_position"
        if endpoint == "START"
        else "finishing_position"
    )
    return sum(
        1
        for order in self._orders.values()
        if self._manhattan_distance(
            position,
            getattr(order, position_attribute)
        ) <= distance
    )
def get_nearest_pending_order(self, position):
    Driver._validate_position(position)
    pending_orders = [
        order
        for order in self._orders.values()
        if order.is_pending()
    ]
    if not pending_orders:
        return None
    nearest = min(
        pending_orders,
        key=lambda order: self._manhattan_distance(
            position,
            order.starting_position
        )
    )
    return nearest.order_id
def get_company_credit(self):
    return self._company_credit
