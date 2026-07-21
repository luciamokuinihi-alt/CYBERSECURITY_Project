class Device:
    def __init__(self,device_id,ip_address):
        self.device_id=device_id
        self.ip_address=ip_address

    def connect(self):
        print(f'Device {self.device_id} with IP {self.ip_address} is connecting to the network')

    def disconnect(self):
        print(f'Device {self.device_id} with IP {self.ip_address} is disconnecting from the network')
        