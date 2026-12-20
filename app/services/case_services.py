from app.models.cases import CaseStatusUpdate, CaseCreate, CaseResponse
from app.repositories.case_repository import CaseRepository
from app.core.exceptions import CaseNotFoundError, DuplicateCaseError, InvalidStatusTransitionError
from typing import List




class CaseService():

    def __init__(self, repository: CaseRepository):
        self.repository = repository
        self.nextid = 100

    def create_case(self, data: CaseCreate) -> CaseResponse:
        new_case = CaseResponse(
            id = self.nextid,
            company_name= data.company_name,
            fiscal_year= data.fiscal_year,
            description= data.description,
            status= "Pending",
            risk_score=0
        )
        self.nextid+=1
        case = self.repository.create_case(new_case)
        if case is None:
            raise DuplicateCaseError("Case with same ID already exists")
        return case

    def get_case(self, case_id:int) -> CaseResponse:
        case = self.repository.get_case(case_id)
        if case is None : 
            raise CaseNotFoundError(f"Case id {case_id} not found in repository")
        else:
            return case

    def get_all_cases(self) -> List[CaseResponse]:
        return self.repository.get_all_cases()


    def update_status(self,case_id:int, status:CaseStatusUpdate) -> CaseResponse:
        approved_status = {
            "Pending" : ["Pending", "Reviewing"],
            "Reviewing" : ["Reviewing", "Completed"],
            "Completed" : ["Completed"]
        }
        validated_status = CaseStatusUpdate.model_validate(status)
        existing_status = self.get_case(case_id).status
        if  validated_status.status not in approved_status[existing_status]:
            raise InvalidStatusTransitionError(f"Error cannot transition from {existing_status} to {validated_status}")

        case =  self.repository.update_status(case_id, validated_status)
        if case is None:
            raise CaseNotFoundError(f"case id {case_id} not found in repository")
        else:
            return case