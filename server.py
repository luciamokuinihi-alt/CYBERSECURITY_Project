from device import Device

class Server(Device):
    def host_service(self):
        print(f'Server {self.device_id} is hosting service')