from device import Device

class Endpoint(Device):
    def monitor_traffic(self):
        print(f'Endpoint {self.device_id} is running a security scan on {self.ip_address}')

        
