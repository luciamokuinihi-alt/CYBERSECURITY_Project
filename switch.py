from device import Device

class Switch(Device):
    def __init__(self, device_id, ip_address,ports):
        super().__init__(device_id, ip_address)
        self.ports = ports
    def forward_frames(self):
        print(f'Switch {self.device_id} is forwarding frames')
        