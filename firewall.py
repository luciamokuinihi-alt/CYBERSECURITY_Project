from device import Device

class Firewall(Device):
    def filter_traffic(self):
        print(f'Firewall blocked {self.ip_address}')
        