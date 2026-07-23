from server import Server
from firewall import Firewall

from asset import Asset
from network_zone import NetworkZone
from security_policy import SecurityPolicy
from audit_log import AuditLog 
from report import Report

server=Server('SRV001','192.168.1.10')
firewall=Firewall('FW001','192.168.1.1')

asset=Asset(1,'Finance Department',)
asset.add_device(server)
asset.add_device(firewall)
asset.display_devices()

zone=NetworkZone('Internal')
zone.add_device(server)
zone.add_device(firewall)
zone.display_devices()

policy=SecurityPolicy('Password Policy',8)
policy.enforce_policy()

print(SecurityPolicy.validate_password('abc123'))
print(SecurityPolicy.validate_password('Strong123'))

AuditLog('Administrator logged in')
AuditLog('Firewall updated')
AuditLog.display_logs()

report=Report(1,'Weekly Security Report')
report.generate()
