from unittest.mock import Mock
from app import processar_pedido

def test_processamento_com_sucesso():
    mock_gateway = Mock()
    mock_gateway.processar.return_value = True
    
    resultado = processar_pedido(1, gateway=mock_gateway)
    
    assert resultado is True
    mock_gateway.processar.assert_called_once()

def test_processamento_falha_pagamento():
    mock_gateway = Mock()
    mock_gateway.processar.return_value = False
    
    resultado = processar_pedido(1, gateway=mock_gateway)
    
    assert resultado is False

def test_processamento_sem_estoque():
    mock_gateway = Mock()
    resultado = processar_pedido(2, gateway=mock_gateway)
    
    assert resultado is False
    mock_gateway.processar.assert_not_called()