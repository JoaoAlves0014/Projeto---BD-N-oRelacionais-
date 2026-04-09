import sqlite3
from src.models.domain import Pedido, Cliente, ItemPedido

class SQLiteRepository:
    def __init__(self, db_path="data/ecommerce.db"):
        self.db_path = db_path

    def get_db_connection(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def buscar_pedido_completo(self, id_pedido: int) -> Optional[Pedido]:
        conn = self.get_db_connection()
        cursor = conn.cursor()

        pedido_row = cursor.execute((id_pedido,)).fetchone()

        if not pedido_row:
            return None

        cliente = Cliente(
            id_cliente=pedido_row['id_cliente'],
            nome=pedido_row['nome'],
            email=pedido_row['email']
        )

        pedido = Pedido(
            id_pedido=pedido_row['id_pedido'],
            data_pedido=pedido_row['data_pedido'],
            status_pedido=pedido_row['status_pedido'],
            cliente=cliente,
            valor_total=pedido_row['valor_total']
        )

        itens_rows = cursor.execute((id_pedido,)).fetchall()

        for row in itens_rows:
            item = ItemPedido(
                id_produto=row['id_produto'],
                nome_produto_snapshot=row['nome_prod'], 
                sku_snapshot=row['sku'],                
                quantidade=row['quantidade'],
                preco_unitario_compra=row['preco_unitario_compra'],
                subtotal=row['subtotal']
            )
            pedido.itens.append(item)

        conn.close()
        return pedido