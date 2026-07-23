class Report:
    def __init__(self,report_id,title):
        self.report_id=report_id
        self.title=title

    def generate(self):
        print(f'Generating report..{self.title}')
        