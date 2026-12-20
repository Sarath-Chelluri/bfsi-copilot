from app.services.case_services import CaseService
from app.repositories.case_repository import CaseRepository
from app.models.cases import CaseResponse, CaseStatusUpdate,CaseCreate
from app.core.exceptions import CaseNotFoundError, DuplicateCaseError, InvalidStatusTransitionError
import pytest
from contextlib import nullcontext 

class TestCaseServices:

    @pytest.fixture(autouse=True)
    def setup_(self):
        self.repo = CaseRepository()
        self.empty_repo = CaseRepository()
        self.service = CaseService(self.repo)
        self.empty_service = CaseService(self.empty_repo)
        self.new_case = CaseCreate(
                    company_name= "Capgemini",
                    fiscal_year= 2100,
                    description= "This is a big company"
                    )
        self.added_case = self.service.create_case(CaseCreate(
                    company_name= "Atlassian",
                    fiscal_year= 2110,
                    description= "This is a JIRA company"
                    ))
        self.dup_response = CaseCreate(
                    company_name= "Duplicate",
                    fiscal_year= 9830,
                    description= "This is a duplicate company"
                    )
        self.cap_case = self.service.create_case(CaseCreate(
                    company_name= "Cap-invent",
                    fiscal_year= 3145,
                    description= "This is a large company"
                    ))
        self.service.update_status(self.cap_case.id, CaseStatusUpdate(status="Reviewing"))
        self.completed_status = self.service.update_status(self.cap_case.id, CaseStatusUpdate(status="Completed"))
        self.cisco_case = self.service.create_case(CaseCreate(
                    company_name= "Cisco",
                    fiscal_year= 3178,
                    description= "This is a semilarge company"
                    ))
        self.reviewing_status = self.service.update_status(self.cisco_case.id, CaseStatusUpdate(status="Reviewing"))
        self.pending_status = self.service.create_case(CaseCreate(
                    company_name= "Cap",
                    fiscal_year= 3189,
                    description= "This is a company"
                    ))
        self.acc_case = self.service.create_case(CaseCreate(
                    company_name= "Accenture",
                    fiscal_year= 6423,
                    description= "This is a medium company"
                    ))

    def test_valid_create_case(self):
        case = self.service.create_case(self.new_case)

        assert self.new_case.company_name == case.company_name
        assert self.new_case.fiscal_year == case.fiscal_year
        assert self.new_case.description == case.description
        assert case.risk_score == 0
        assert case.status == "Pending"

    def test_create_case_duplicate_id(self):
        new_added_case = self.service.create_case(self.new_case)
        before_modification = new_added_case.model_copy(deep=True)
        length_before_duplicate = len(self.service.repository.cases.values())
        self.service.nextid -= 1
        with pytest.raises(DuplicateCaseError):
            self.service.create_case(self.dup_response)

        assert self.service.repository.cases[new_added_case.id] == before_modification
        assert len(self.service.repository.cases.values()) == length_before_duplicate

    def test_unique_ids(self): 
        case_1 = self.service.create_case(self.new_case)
        case_2 = self.service.create_case(self.dup_response)

        assert case_1.id != case_2.id

    def test_get_testcase(self):
        case = self.service.get_case(self.added_case.id)

        assert case == self.added_case

    def test_get_testcase_invalid_id(self):
        with pytest.raises(CaseNotFoundError):
            self.service.get_case(888)

    def test_get_all_cases(self):
        cases = self.service.get_all_cases()

        assert cases == list(self.service.repository.cases.values())
        assert len(cases) == 5
    
    def test_get_all_cases_from_empty_repo(self):
        cases = self.empty_service.get_all_cases()

        assert cases == []

    def test_update_status(self):
        before_update = self.acc_case.model_copy(deep=True)
        status_before_update = before_update.status
        case = self.service.update_status(self.acc_case.id, CaseStatusUpdate(status="Reviewing"))

        assert status_before_update != case.status
        assert before_update.company_name == case.company_name
        assert before_update.fiscal_year == case.fiscal_year
        assert before_update.description == case.description
        assert before_update.risk_score == case.risk_score
        assert before_update.id == case.id
        assert case.status == "Reviewing"
        assert self.service.repository.cases[self.acc_case.id].status == "Reviewing"


    @pytest.mark.parametrize("case, status, expectation",[
        pytest.param( lambda self: self.pending_status, CaseStatusUpdate(status="Pending"), nullcontext("Pending")),
        pytest.param(lambda self: self.pending_status, CaseStatusUpdate(status="Reviewing"), nullcontext("Reviewing")),
        pytest.param(lambda self: self.pending_status, CaseStatusUpdate(status="Completed"), pytest.raises(InvalidStatusTransitionError)),
        pytest.param( lambda self: self.reviewing_status, CaseStatusUpdate(status="Pending"), pytest.raises(InvalidStatusTransitionError)),
        pytest.param(lambda self: self.reviewing_status, CaseStatusUpdate(status="Reviewing"), nullcontext("Reviewing")),
        pytest.param(lambda self: self.reviewing_status, CaseStatusUpdate(status="Completed"), nullcontext("Completed")),
        pytest.param( lambda self: self.completed_status, CaseStatusUpdate(status="Pending"), pytest.raises(InvalidStatusTransitionError)),
        pytest.param(lambda self: self.completed_status, CaseStatusUpdate(status="Reviewing"), pytest.raises(InvalidStatusTransitionError)),
        pytest.param(lambda self: self.completed_status, CaseStatusUpdate(status="Completed"), nullcontext("Completed"))
    ] )
    def test__invalid_update_status(self,case, status, expectation):
        case = case(self)
        before_update = case.model_copy(deep=True)
        status_before_update = before_update.status
        with expectation as expected_status:
            self.service.update_status(case.id, status)
        
        updated_case = self.service.repository.cases[case.id]
        if isinstance(expectation, nullcontext):
            assert updated_case.status == expected_status
        else:
            assert updated_case.status == before_update.status
        assert before_update.company_name == updated_case.company_name
        assert before_update.fiscal_year == updated_case.fiscal_year
        assert before_update.description == updated_case.description
        assert before_update.risk_score == updated_case.risk_score
        assert before_update.id == updated_case.id
            

    def test_update_status_empty_repo(self):
        with pytest.raises(CaseNotFoundError):
            self.empty_service.update_status(self.acc_case.id, CaseStatusUpdate(status="Reviewing"))



    





    