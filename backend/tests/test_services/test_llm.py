from app.services.llm_service import LLMService


def test_llm_service_stub():
    service = LLMService()
    result = service.analyze('ping')
    assert result['result'] == 'stub'
