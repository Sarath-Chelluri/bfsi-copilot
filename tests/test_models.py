from app.models.cases import CaseStatusUpdate,CaseResponse,CaseCreate
import pytest
from pydantic import ValidationError


class TestCaseCreate:

    def test_valid_input(self):
        case = CaseCreate(
            company_name="Capgemini", 
            fiscal_year=2012, 
            description="This is a multimillion dollar company"
        )

        assert case.company_name == "Capgemini"
        assert case.fiscal_year == 2012
        assert case.description == "This is a multimillion dollar company"

    def test_invalid_company_name(self):
        with pytest.raises(ValidationError):
            CaseCreate(
                company_name="", 
                fiscal_year=2012, 
                description="This is a multimillion dollar company"
            )

    def test_invalid_fiscal_year(self):
        with pytest.raises(ValidationError):
            CaseCreate(
                company_name="Accenture", 
                fiscal_year=1999, 
                description="This is a multimillion dollar company"
            )

    def test_invalid_description(self):
        with pytest.raises(ValidationError):
            CaseCreate(
                company_name="Accenture", 
                fiscal_year=2000, 
                description="Company"
            )

class TestCaseResponse:

    def test_valid_input(self):
        case_response = CaseResponse(
            id= 123,
            company_name= "Capgemini",
            fiscal_year= 2100,
            description= "This is a big company",
            status= "Completed",
            risk_score= 0 
        )

        assert case_response.id == 123
        assert case_response.company_name == "Capgemini"
        assert case_response.fiscal_year == 2100
        assert case_response.description == "This is a big company"
        assert case_response.status == "Completed"
        assert case_response.risk_score == 0

    def test_invalid_status(self):
        with pytest.raises(ValidationError):
            CaseResponse(
                id= 123,
                company_name= "Capgemini",
                fiscal_year= 2100,
                description= "This is a big company",
                status= "Open",
                risk_score= 0 
            )

class TestCaseStatusUpdate:
    def test_valid_input(self):
        status = CaseStatusUpdate(
            status="Reviewing"
        )

        assert status.status == "Reviewing"

    def test_invalid_status(self):
            with pytest.raises(ValidationError):
                CaseStatusUpdate(
                    status= "Open"
                )