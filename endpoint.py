from device import Device

class Endpoint(Device):
    def __init__(self, device_id, ip_address,user):
        super().__init__(device_id, ip_address)
        self.user = user
    def monitor_traffic(self):
        print(f'Endpoint {self.device_id} is running a security scan on {self.ip_address}')

        
