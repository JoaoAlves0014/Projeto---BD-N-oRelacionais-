PEDIDO_V3_SCHEMA = {
    "$jsonSchema": {
        "bsonType": "object",
        "required": ["data_pedido", "status_pedido", "cliente", "itens", "financeiro_resumo"],
        "properties": {
            "data_pedido": {"bsonType": "date"},  
            "status_pedido": {"bsonType": "string"},
            "cliente": {
                "bsonType": "object",
                "required": ["id_cliente", "nome", "email"],
                "properties": {
                    "id_cliente": {"bsonType": "string"},
                    "nome": {"bsonType": "string"},
                    "email": {"bsonType": "string"}
                }
            },
            "itens": {
                "bsonType": "array",  
                "minItems": 1,
                "items": {
                    "bsonType": "object",
                    "required": ["id_produto", "quantidade", "preco_unitario_compra"],
                    "properties": {
                        "id_produto": {"bsonType": "string"},
                        "nome_produto_snapshot": {"bsonType": "string"}, 
                        "sku_snapshot": {"bsonType": "string"},          
                        "quantidade": {"bsonType": "int"},
                        "preco_unitario_compra": {"bsonType": "double"}, 
                        "subtotal": {"bsonType": "double"}
                    }
                }
            },
            "pagamento": {
                "bsonType": "object",
                "properties": {
                    "tipo_pagamento": {"bsonType": "string"},
                    "status_pagamento": {"bsonType": "string"},
                    "parcelas": {"bsonType": "int"}
                }
            },
            "entrega": {
                "bsonType": "object",
                "properties": {
                    "status_entrega": {"bsonType": "string"},
                    "endereco_snapshot": { 
                        "bsonType": "object",
                        "properties": {
                            "logradouro": {"bsonType": "string"},
                            "cidade": {"bsonType": "string"},
                            "estado": {"bsonType": "string"}
                        }
                    }
                }
            },
            "financeiro_resumo": {
                "bsonType": "object",
                "required": ["valor_total"],
                "properties": {
                    "valor_produtos": {"bsonType": "double"},
                    "valor_frete": {"bsonType": "double"},
                    "valor_desconto": {"bsonType": "double"},
                    "valor_total": {"bsonType": "double"}
                }
            }
        }
    }
}