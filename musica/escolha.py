"""Escolha da música dos vídeos (prostata.pt, artrose.pt e Info Imobiliária).

As faixas estão nesta pasta (NN-nome.mp3), todas do Pixabay (Pixabay Content License:
uso comercial permitido, sem atribuição obrigatória). Escolhidas pelo Marco a 14/12/2026.

Rotação sem estado: a faixa depende da data de publicação do vídeo, por isso
dois vídeos seguidos da mesma marca nunca têm a mesma faixa e as três marcas
não usam a mesma faixa no mesmo dia.
"""
import datetime, os, subprocess, zlib

PASTA = os.path.dirname(os.path.abspath(__file__))
FAIXAS = sorted(f for f in os.listdir(PASTA) if f.endswith(".mp3"))
DESVIO = {"prostata": 0, "artrose": 8, "info": 15}  # cada marca começa num ponto diferente da lista


def _dias(data):
    d = datetime.date.fromisoformat(str(data)[:10])
    return (d - datetime.date(2026, 1, 1)).days


def _dur(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                         capture_output=True, text=True).stdout
    return float(out or 0)


def escolhe(marca, data=None, n=0, chave="", faixa=None):
    """Devolve (caminho_da_faixa, segundo_de_inicio).
    marca: prostata | artrose | info. data: AAAA-MM-DD da publicação. n: n.º do vídeo nesse dia (0, 1, 2).
    faixa: força uma faixa (nome do ficheiro ou índice); usar só se o Marco pedir uma faixa concreta."""
    N = len(FAIXAS)
    if faixa is not None:
        i = faixa if isinstance(faixa, int) else FAIXAS.index(faixa)
        volta = 0
    elif data:
        k = _dias(data) * (3 if marca == "info" else 1) + n
        i = (k + DESVIO.get(marca, 0)) % N
        volta = k // N
    else:  # sem data: pela chave da peça
        i = zlib.crc32(chave.encode()) % N
        volta = 0
    p = os.path.join(PASTA, FAIXAS[i % N])
    # na 1.ª volta começa do início; nas seguintes, noutro trecho, para não soar sempre igual
    ini = 0 if volta == 0 else (volta * 23) % max(1, int(_dur(p)) - 45)
    return p, ini
