from app.models.cases import CaseStatusUpdate, CaseCreate, CaseResponse
from app.repositories.case_repository import CaseRepository
from app.core.exceptions import CaseNotFoundError
from typing import List




class CaseService():

    def __init__(self, repository: CaseRepository):
        self.repository = repository
        self.nextid = 100

    def create_case(self, data: CaseCreate) -> CaseResponse:
        case = CaseResponse(
            id = self.nextid,
            company_name= data.company_name,
            fiscal_year= data.fiscal_year,
            description= data.description,
            status= "Pending",
            risk_score=0
        )
        self.nextid+=1

        return self.repository.create_case(case)

    def get_case(self, case_id:int) -> CaseResponse:
        case = self.repository.get_case(case_id)
        
        if case is None : 
            raise CaseNotFoundError(f"case id {case_id} not found in repository")
        else:
            return case

    def get_all_cases(self) -> List[CaseResponse]:
        return self.repository.get_all_cases()


    def update_status(self,case_id:int, status:CaseStatusUpdate) -> CaseResponse:
        validated_status = CaseStatusUpdate.model_validate(status)
        case =  self.repository.update_status(case_id, validated_status.status)
        if case is None:
            raise CaseNotFoundError(f"case id {case_id} not found in repository")
        else:
            return case