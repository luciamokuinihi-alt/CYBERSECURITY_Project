from device import Device

class Router(Device):
    def route_traffic(self):
        print(f'Router {self.device_id} is routing traffic to IP {self.ip_address}')