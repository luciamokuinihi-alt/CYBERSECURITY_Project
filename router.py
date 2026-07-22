from device import Device

class Router(Device):
    def __init__(self, device_id, ip_address,ports):
        super().__init__(device_id,ip_address)
        self.ip_address = ip_address
        self.ports = ports

    def route_traffic(self):
        print(f'Router {self.device_id} is routing traffic to IP {self.ip_address}')
    