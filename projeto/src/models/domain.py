from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

@dataclass
class Cliente:
    id_cliente: str
    nome: str
    email: str

@dataclass
class ItemPedido:
    id_produto: str
    nome_produto_snapshot: str  
    sku_snapshot: str           
    quantidade: int
    preco_unitario_compra: float 
    subtotal: float

@dataclass
class Pedido:
    id_pedido: int
    data_pedido: datetime
    status_pedido: str
    cliente: Cliente
    itens: List[ItemPedido] = field(default_factory=list) 
    valor_total: float = 0.0
    
    pagamento: Optional[dict] = None 
    entrega: Optional[dict] = None
    financeiro_resumo: Optional[dict] = None