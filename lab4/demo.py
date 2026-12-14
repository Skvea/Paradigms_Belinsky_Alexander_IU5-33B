from unittest.mock import MagicMock
from src.order_service import OrderService, PaymentGatewayClient
from src.patterns import VipPricing

gw = MagicMock(spec=PaymentGatewayClient)
gw.charge.return_value = "txn_demo_77"

svc = OrderService(gw, VipPricing(20.0))
result = svc.place_order("vip_1", "espresso", ["oat_milk", "caramel"])
print(result)
