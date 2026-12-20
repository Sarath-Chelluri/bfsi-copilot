from app.models.cases import CaseResponse,CaseStatusUpdate

class CaseRepository():

    def __init__(self):
        self.cases :dict[int,CaseResponse] = {}

    def create_case(self, case: CaseResponse) -> CaseResponse | None:
        if case.id in self.cases.keys():
            return None
        self.cases[case.id] = case
        return self.cases[case.id]

    def get_case(self, case_id:int) -> CaseResponse | None:
        if case_id in self.cases.keys():
            return self.cases[case_id]
        return None

    def get_all_cases(self) -> list[CaseResponse]:
        return list(self.cases.values())

    def update_status(self, case_id: int, updated_info: CaseStatusUpdate) -> CaseResponse | None:
        if case_id in self.cases.keys():
            setattr(self.cases[case_id], "status", updated_info.status)
            return self.cases[case_id]
        return None