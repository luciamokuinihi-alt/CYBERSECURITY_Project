from device import Device

class Firewall(Device):
    def __init__(self, device_id, ip_address,rules):
        super().__init__(device_id, ip_address)
        self.rules = rules 
    def filter_traffic(self):
        print(f'Firewall blocked {self.ip_address}')
        