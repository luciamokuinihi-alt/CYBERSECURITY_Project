from device import Device

class Server(Device):
    def __init__(self, device_id, ip_address, operating_system):
        super().__init__(device_id, ip_address)
        self.operating_system = operating_system
    def host_service(self):
        print(f'Server {self.device_id} is hosting service')
    