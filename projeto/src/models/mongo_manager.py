from pymongo import MongoClient
from src.models.mongo_schemas import PEDIDO_V3_SCHEMA

class MongoManager:
    def __init__(self, connection_string="mongodb://localhost:27017/", db_name="ecommerce_db"):
        self.client = MongoClient(connection_string)
        self.db = self.client[db_name]

    def setup_collection(self):
        """Cria ou atualiza a coleção 'pedidos' com o validador da Versão 3"""
        collection_name = "pedidos_v3"
        
        if collection_name not in self.db.list_collection_names():
            self.db.create_collection(collection_name, validator=PEDIDO_V3_SCHEMA)
        else:
            self.db.command("collMod", collection_name, validator=PEDIDO_V3_SCHEMA)
        
        return self.db[collection_name]

    def insert_pedido(self, documento_pedido):
        """Insere o documento completo do pedido (Versão 3)"""
        colecao = self.setup_collection()
        try:
            result = colecao.insert_one(documento_pedido)
            print(f"Pedido inserido com sucesso! ID: {result.inserted_id}")
            return result.inserted_id
        except Exception as e:
            print(f"Erro na validação do Schema: {e}")
            return None