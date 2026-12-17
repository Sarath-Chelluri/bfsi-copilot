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

        


    def test_invalid_fiscial_year(self):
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

