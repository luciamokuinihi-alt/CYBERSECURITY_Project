class Alert:
    def __init__(self,alert_id,message):
        self.alert_id=alert_id
        self.message=message

        def send(self):
            print(f'Alert {self.alert_id} sent: {self.message}')