from app.repositories.case_repository import CaseRepository
from app.models.cases import CaseResponse,CaseStatusUpdate
import pytest


class TestCaseRepository:

    @pytest.fixture(autouse=True)
    def setup(self):
        self.repo = CaseRepository()
        self.empty_repo = CaseRepository()
        self.case_response = CaseResponse(
                    id= 123,
                    company_name= "Capgemini",
                    fiscal_year= 2100,
                    description= "This is a big company",
                    status= "Completed",
                    risk_score= 0 
                    )
        self.cap_case = self.repo.create_case(CaseResponse(
                    id= 231,
                    company_name= "Cap-invent",
                    fiscal_year= 3145,
                    description= "This is a large company",
                    status= "Pending",
                    risk_score= 0 
                    ))
        self.acc_case = self.repo.create_case(CaseResponse(
                    id= 999,
                    company_name= "Accenture",
                    fiscal_year= 6423,
                    description= "This is a medium company",
                    status= "Reviewing",
                    risk_score= 0 
                    ))
        self.dup_response = CaseResponse(
                    id= 999,
                    company_name= "Duplicate",
                    fiscal_year= 9830,
                    description= "This is a duplicate company",
                    status= "Pending",
                    risk_score= 10 
                    )
        
        
    def test_create_case(self):        
        case = self.repo.create_case( case = self.case_response   )

        assert case == self.case_response
        assert self.repo.cases[self.case_response.id] == case


    def test_get_case(self):
        case = self.repo.get_case(self.acc_case.id)

        assert case == self.acc_case

    def test_invalid_id_get_case(self):
        case = self.repo.get_case(555)

        assert case is None

    def test_get_all_cases(self):
        cases = self.repo.get_all_cases()

        assert cases == list(self.repo.cases.values())
        assert len(cases) == 2

    def test_get_all_cases_from_empty_repo(self):
        cases = self.empty_repo.get_all_cases()

        assert cases == []

    def test_update_status(self):
        before_update = self.acc_case.model_copy(deep=True)
        status_before_update = before_update.status
        case = self.repo.update_status(self.acc_case.id, CaseStatusUpdate(status="Completed"))

        assert status_before_update != case.status
        assert before_update.company_name == case.company_name
        assert before_update.fiscal_year == case.fiscal_year
        assert before_update.description == case.description
        assert before_update.risk_score == case.risk_score
        assert before_update.id == case.id
        assert case.status == "Completed"
        assert self.repo.cases[self.acc_case.id].status == "Completed"

    def test_update_status_empty_repo(self):
        case = self.empty_repo.update_status(self.acc_case.id, CaseStatusUpdate(status="Completed"))

        assert case is None