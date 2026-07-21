from device import Device

class Switch(Device):
    def forward_frames(self):
        print(f'Switch {self.device_id} is forwarding frames')
        