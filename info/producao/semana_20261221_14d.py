"""Lote de 21/12/2026 a 3/1/2027 (14 dias): junta as duas semanas para o render e a fila."""
from semana_20261221 import D as _DA, P as _PA
from semana_20261228 import D as _DB, P as _PB
D = {**_DA, **_DB}
P = {**_PA, **_PB}
