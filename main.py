from user import User
from administrator import Administrator
from analyst import Analyst
from employee import Employee
from guest import Guest
from auditor import Auditor

from device import Device
from server import Server
from router import Router
from firewall import Firewall
from switch import Switch
from endpoint import Endpoint


def main():

    # Test users
    user1 = User("John", "john@email.com")
    admin1 = Administrator("Alice", "alice@email.com")
    analyst1 = Analyst("Mark", "mark@email.com")
    employee1 = Employee("Sarah", "sarah@email.com")
    guest1 = Guest("Guest", "guest@email.com")
    auditor1 = Auditor("David", "david@email.com")


    print(user1)
    print(admin1)
    print(analyst1)
    print(employee1)
    print(guest1)
    print(auditor1)


    # Test devices
    server1 = Server("Server-01", "192.168.1.10")
    router1 = Router("Router-01", "192.168.1.1")
    firewall1 = Firewall("Firewall-01", "192.168.1.2")
    switch1 = Switch("Switch-01", "192.168.1.3")
    endpoint1 = Endpoint("Laptop-01", "192.168.1.20")


    print(server1)
    print(router1)
    print(firewall1)
    print(switch1)
    print(endpoint1)


if __name__ == "__main__":
    main()