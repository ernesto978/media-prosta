"""Funções comuns do plano: legendas, horas UTC (zoneinfo Europe/Lisbon) e entradas da fila.
Cada módulo semana_AAAAMMDD.py define D (specs) e P (plano) e usa estas funções."""
import datetime as dt
from zoneinfo import ZoneInfo
LEG = "Informação geral. Confirma com um advogado ou solicitador."
TAIL = "\n\nInfo Imobiliária, by OMNI"
LINK = "infoimobiliaria.com\n(Link também na bio.)"


def cap(lines, fonte, tags, leg=True):
    t = "\n".join(lines) + "\n\n" + LINK + "\n\nFonte: " + fonte
    if leg:
        t += "\n" + LEG
    return t + TAIL + "\n\n" + " ".join("#" + x for x in tags)


def novo_P():
    P = {}

    def add(k, hora, tipo, assunto, fonte, lines, tags, leg=True, yt=None):
        P[k] = dict(hora=hora, tipo=tipo, assunto=assunto, fonte=fonte, legenda=cap(lines, fonte, tags, leg), yt=yt)
    return P, add


def verifica(P):
    assert not any("—" in v["legenda"] or "—" in (v["yt"] or "") for v in P.values()), "travessão"
    assert all(len(v["yt"]) <= 100 for v in P.values() if v["yt"])
    assert all(len(v["legenda"].split("\n\n")[-1].split()) == 5 for v in P.values()), "5 hashtags"
    assert all("#infoimobiliária" in v["legenda"] for v in P.values())
    assert not any("você" in v["legenda"].lower() for v in P.values())
    assert all(v["yt"] for v in P.values() if v["tipo"] == "video")


def utc(P, key, minutos=0):
    d = dt.date(int(key[:4]), int(key[4:6]), int(key[6:8])); h, m = map(int, P[key]["hora"].split(":"))
    l = dt.datetime(d.year, d.month, d.day, h, m, tzinfo=ZoneInfo("Europe/Lisbon")) + dt.timedelta(minutes=minutos)
    return l.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:00.000Z")


def entradas(P, commit):
    out = []
    for k, v in P.items():
        d = k[:8]; t = k[8:]
        base = f"infoimobiliaria-{d}-"
        if t.startswith("v"):
            fs = [base + f"video-{t[1]}.mp4"]; st = [dict(ficheiros=fs, scheduledAt_utc=utc(P, k, 25), nota="reutiliza o mp4 (info/m/)")]
        elif t == "c":
            fs = [base + f"carrossel-{i}.jpg" for i in range(1, 6)]
            st = [dict(ficheiros=[f.replace(".jpg", "-story.jpg")], scheduledAt_utc=utc(P, k, 30 + 12 * i)) for i, f in enumerate(fs)]
        else:
            fs = [base + "imagem.jpg"]; st = [dict(ficheiros=[fs[0].replace(".jpg", "-story.jpg")], scheduledAt_utc=utc(P, k, 30))]
        e = dict(data=f"{d[:4]}-{d[4:6]}-{d[6:]}", hora_lisboa=v["hora"], scheduledAt_utc=utc(P, k), tipo=v["tipo"], assunto=v["assunto"], fonte=v["fonte"],
                 ficheiros=fs, commit=commit, legenda=v["legenda"], stories=st)
        if v["yt"]:
            e["titulo_youtube"] = v["yt"]
        e["estado"] = "pronto"; e["stories_estado"] = "por agendar"
        out.append(e)
    return sorted(out, key=lambda e: e["scheduledAt_utc"])
