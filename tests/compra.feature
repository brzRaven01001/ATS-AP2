Feature: Compra de Produto
  Scenario: Compra com Sucesso
    Given que eu tenho um produto com estoque
    When eu finalizo a compra
    Then o pedido deve ser processado com sucesso