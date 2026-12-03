"""Rotação de formatos de capa da Info Imobiliária.
Formatos: foto (fundo fotográfico escurecido), solido (pastel da série), navy (azul escuro), topo (faixa de foto + pastel).
Regra: nunca duas peças seguidas (por ordem de publicação) com o mesmo formato; a mesma foto não se repete perto.
Fotos: banco em fotos/ (24 imagens do blog do site)."""
import re
CICLO = ["foto", "solido", "topo", "navy"]
# tema (texto depois do «·» da etiqueta, em maiúsculas) -> fotos adequadas
POOL = {
 "CRÉDITO": ["foto-05.jpg", "foto-16.jpg", "foto-17.jpg", "foto-23.jpg", "foto-24.jpg", "foto-08.jpg"],
 "ARRENDAR": ["foto-22.jpg", "foto-20.jpg", "foto-19.jpg", "foto-09.jpg", "foto-21.jpg", "foto-08.jpg"],
 "VENDER": ["foto-18.jpg", "foto-10.jpg", "foto-03.jpg", "foto-19.jpg", "foto-06.jpg", "foto-14.jpg"],
 "IMPOSTOS": ["foto-07.jpg", "foto-09.jpg", "foto-24.jpg", "foto-17.jpg"],
 "CASA E VIDA": ["foto-04.jpg", "foto-21.jpg", "foto-14.jpg", "foto-10.jpg"],
 "OBRAS": ["foto-12.jpg", "foto-04.jpg", "foto-13.jpg"],
 "CASA": ["foto-11.jpg", "foto-10.jpg", "foto-04.jpg"],
 "CONDOMÍNIO": ["foto-13.jpg", "foto-14.jpg", "foto-02.jpg", "foto-21.jpg"],
 "COMPRAR": ["foto-15.jpg", "foto-03.jpg", "foto-06.jpg", "foto-18.jpg", "foto-10.jpg"],
 "SEGUROS": ["foto-11.jpg", "foto-10.jpg"],
 "MERCADO": ["foto-02.jpg", "foto-13.jpg", "foto-24.jpg"],
 "PROCESSO": ["foto-06.jpg", "foto-15.jpg", "foto-01.jpg", "foto-04.jpg"],
}
def tema(label):
    t = (label or "").split("·")[-1].strip().upper()
    return t if t in POOL else "CASA E VIDA"
def atribui(ordem, specs, ultimo=None, usadas=None):
    """ordem: chaves por ordem de publicação; specs: {chave: spec}; devolve {chave: fundo}.
    ultimo: formato da peça anterior à primeira; usadas: lista das últimas fotos usadas."""
    usadas = list(usadas or []); out = {}; prev = ultimo; i = 0
    for k in ordem:
        modo = CICLO[i % len(CICLO)]
        if modo == prev: i += 1; modo = CICLO[i % len(CICLO)]
        i += 1; prev = modo
        f = {"modo": modo}
        if modo in ("foto", "topo"):
            pool = POOL[tema(specs[k].get("label"))]
            livre = [p for p in pool if p not in usadas[-8:]] or pool
            f["foto"] = livre[0]; usadas.append(livre[0])
        out[k] = f
    return out
