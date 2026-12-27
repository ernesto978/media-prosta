"""Renderiza uma semana de peças da Info Imobiliária.
Uso: python3 render_semana.py <modulo_com_D> <pasta_de_saida>
O módulo define D = {chave: peça}. Chaves: AAAAMMDD + v1|v2|v3 (vídeos), c (carrossel), i (imagem).
Saída (nomes finais, prontos a publicar):
  infoimobiliaria-AAAAMMDD-video-N.mp4  (+ -capa.jpg, só para ver)
  infoimobiliaria-AAAAMMDD-carrossel-N.jpg e infoimobiliaria-AAAAMMDD-imagem.jpg (1080x1350)
  versões para stories (1080x1920): ...-story.jpg
Os vídeos levam música (volume 0,35, faixas de <repo>/musica/) e a capa é o fotograma dos 3 s."""
import sys, os, importlib, re
from PIL import Image
import engine as e
from modelos import walk
mod, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
D = walk(importlib.import_module(mod).D)
import json, formatos
def _ordem(D):
    """chaves por hora de publicação (lida da fila, se existir); sem fila, ordem das chaves."""
    h = {}
    try:
        for p in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fila", "fila.json")))["pecas"]:
            f = p["ficheiros"][0]; m = re.match(r"infoimobiliaria-(\d{8})-(video-(\d)|carrossel-1\.jpg|imagem\.jpg)", f)
            if m:
                k = m.group(1) + ("v" + m.group(3) if m.group(3) else "c" if "carrossel" in f else "i"); h[k] = p["scheduledAt_utc"]
    except Exception: pass
    try:
        import plano_comum as pc; P = getattr(importlib.import_module(mod), "P", {})
        for k in P:
            if k not in h: h[k] = pc.utc(P, k)
    except Exception: pass
    return sorted(D, key=lambda k: (h.get(k, "9"), k))
if not any("fundo" in v for v in D.values()):
    _ord = _ordem(D); _ult = os.environ.get("FORMATO_ANTERIOR") or None
    for k, f in formatos.atribui(_ord, D, ultimo=_ult).items(): D[k]["fundo"] = f
    print("formatos:", " ".join(f"{k}={D[k]['fundo']['modo']}" for k in _ord), flush=True)
def _pad(spec, im):
    m = (spec.get("fundo") or {}).get("modo", "solido")
    return (17, 30, 54) if m in ("foto", "navy") else e.BG[spec["series"]]
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "musica"))
import escolha  # faixas reais em <repo>/musica/ (escolhidas pelo Marco a 14/12/2026)
def musica(d, n):
    """faixa e ponto de partida pela data de publicação e n.º do vídeo no dia: nunca a mesma faixa em vídeos seguidos"""
    return escolha.escolhe("info", data=f"{d[:4]}-{d[4:6]}-{d[6:]}", n=int(n) - 1)
def nome(k, suf):
    m = re.fullmatch(r"(\d{8})(v[123]|c|i)", k)
    assert m, f"chave inválida: {k}"
    d, t = m.groups()
    return d, t
vi = 0
for k, spec in D.items():
    d, t = nome(k, "")
    if "kind" in spec:
        pre = os.path.join(out, f"tmp-{k}")
        for i, p in enumerate(e.render_static(spec, pre), 1):
            im = Image.open(p).convert("RGB"); bg = _pad(spec, im)
            base = f"infoimobiliaria-{d}-" + (f"carrossel-{i}" if t == "c" else "imagem")
            im.save(os.path.join(out, base + ".jpg"), quality=84, optimize=True)
            s = Image.new("RGB", (1080, 1920), bg); s.paste(im, (0, (1920 - im.height) // 2))
            s.save(os.path.join(out, base + "-story.jpg"), quality=84, optimize=True); os.remove(p)
        print(k, "ok", flush=True)
    else:
        n = t[1]
        f = os.path.join(out, f"infoimobiliaria-{d}-video-{n}.mp4")
        _t, _s = musica(d, n); print('   música:', os.path.basename(_t), _s); dur = e.render_video(spec, f, audio=_t, audio_start=_s); vi += 1
        print(k, round(dur, 1), "s", flush=True)
print("FIM")
