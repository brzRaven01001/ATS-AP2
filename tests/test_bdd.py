from pytest_bdd import scenarios, given, when, then
from unittest.mock import Mock
from app import processar_pedido

scenarios('compra.feature')

@given('que eu tenho um produto com estoque', target_fixture="contexto_compra")
def produto_em_estoque():
    mock_gateway = Mock()
    mock_gateway.processar.return_value = True
    return {"produto_id": 1, "gateway": mock_gateway}

@when('eu finalizo a compra')
def finaliza_compra(contexto_compra):
    resultado = processar_pedido(
        contexto_compra["produto_id"], 
        gateway=contexto_compra["gateway"]
    )
    contexto_compra["resultado"] = resultado

@then('o pedido deve ser processado com sucesso')
def valida_sucesso(contexto_compra):
    assert contexto_compra["resultado"] is True