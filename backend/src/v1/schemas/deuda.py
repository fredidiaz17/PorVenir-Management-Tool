from pydantic import BaseModel

class DeudaAbono(BaseModel):
    monto_abonado: float


class DeudaPatch(BaseModel):
    saldo_pendiente: float | None = None
    estado: bool | None = None
    id_cliente: int | None = None
