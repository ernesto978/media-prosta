# Info Imobiliária - 21 a 27/12/2026. Factos lidos nos artigos publicados do site (7 a 20/12/2026) e em imprensa (17/12/2026); contas verificadas abaixo.
from modelos import V, C, I, END
from plano_comum import novo_P, verifica
import datetime as dt

pm = lambda P, t, n=360: (lambda r: P * r / (1 - (1 + r) ** -n))(t / 12)
fm = lambda v: f"{v:,.2f}".replace(",", " ").replace(".", ",")
# FINE: proposta A (3,40% e 600 € de comissões) contra B (3,10% e 30 €/mês de produtos)
assert fm(pm(150000, .034)) == "665,22" and fm(pm(150000, .031)) == "640,52"
assert fm(pm(150000, .034) * 360) == "239 479,87" and fm(pm(150000, .031) * 360) == "230 588,86"
assert fm(pm(150000, .034) * 360 + 600) == "240 079,87" and fm(pm(150000, .031) * 360 + 30 * 360) == "241 388,86"
assert fm(pm(150000, .031) * 360 + 10800 - pm(150000, .034) * 360 - 600) == "1 308,99"
# datas
assert dt.date(2027, 1, 11) + dt.timedelta(30) == dt.date(2027, 2, 10)
assert dt.date(2027, 6, 1) + dt.timedelta(120) == dt.date(2027, 9, 29)
assert dt.date(2027, 9, 2) + dt.timedelta(120) == dt.date(2027, 12, 31) and dt.date(2027, 11, 2) + dt.timedelta(90) == dt.date(2028, 1, 31)
# selo
assert 180000 * .008 == 1440 and 180000 * .10 == 18000 and round(180000 * .108) == 19440 and 19440 / 10 == 1944 and round(1440 / 7, 2) == 205.71
# IMT jovem
assert round(250000 * .07 - 10457.96, 2) == 7042.04 and 250000 * .008 == 2000 and round(7042.04 + 2000, 2) == 9042.04
# comprar vs arrendar
assert 1431 - 1205 == 226 and round(226 / 1431 * 100) == 16 and 1957 - 1917 == 40 and 1485 - 1295 == 190 and round(190 / 1295 * 100) == 15
# janelas
assert 325 - 116 == 209 and round(209 / 325 * 100) == 64 and round(3000 / 209, 1) == 14.4 and round(5000 / 209, 1) == 23.9 and round(7000 / 209, 1) == 33.5
# planta
assert 300000 * .2 == 60000 and 300000 * .1 == 30000 and 60000 + 30000 + 30000 == 120000 and 120000 / 300000 == .4 and 300000 - 120000 == 180000
# PERSI
assert [round(650 * .075 / 360 * d, 2) for d in (15, 30, 60, 90)] == [2.03, 4.06, 8.12, 12.19] and 650 * .04 == 26
assert [round(650 * .075 / 360 * d + 26, 2) for d in (15, 90)] == [28.03, 38.19]
# terminar contrato
assert 750 * 3 == 2250
# IRS rendas
assert 800 * 12 == 9600 and 9600 * .1 == 960 and 9600 * .25 == 2400 and 2400 - 960 == 1440
# preço pedido
assert 80 * 3273 == 261840 and 261840 * .1 == 26184 and round(261840 / 1.068) == 245169 and 261840 - 245169 == 16671
# BdP
assert 100000 * 2.4 == 240000 and round(500 * 2.14) == 1070 and 1070 - 500 == 570 and 570 * 12 == 6840
# prestação média
assert 455 - 37 == 418 and 37 * 12 == 444 and 455 - 267 == 188 and round(188 / 267 * 100, 1) == 70.4
# OE2027 amortização
assert 10000 * .005 == 50 and 25000 * .005 == 125
# mais-valias segundas casas
assert 280000 - 160000 == 120000 and 400000 - 160000 == 240000 and 240000 * .25 == 60000
# BCE
assert round(pm(150000, .039), 2) == 707.5 and round(pm(150000, .0415), 2) == 729.15 and round(729.15 - 707.50, 2) == 21.65 and round(21.65 * 12, 2) == 259.80
# dedução rendas
assert 450 * 12 == 5400 and 5400 * .15 == 810 and 600 * 12 * .15 == 1080 and min(1080, 900) == 900
# IMI
assert 500 * 1.03 == 515 and 600 * 1.03 == 618 and round(618 - 600) == 18

D = {}
P, add = novo_P()
H = lambda *a: list(a)

# ================= SEG 21/12 =================
D["20261221v1"] = V("Conta", "A CONTA DA SEMANA · CRÉDITO", "Exemplo calculado. 150 000 €, 30 anos, taxa fixa. Sem seguros nem impostos.", [
    [("h", "A taxa mais baixa nem sempre é a proposta mais barata", 66), ("p", "Duas propostas para 150 000 €.", 44)],
    [("card", "PROPOSTA A", "TAN de 3,40% e 600 € de comissões. Prestação de 665,22 €.")],
    [("card", "PROPOSTA B", "TAN de 3,10%, mas só com produtos que custam 30 € por mês. Prestação de 640,52 €.")],
    [("pair", ("A PAGA NO TOTAL", "240 079,87 €"), ("B PAGA NO TOTAL", "241 388,86 €"))],
    [("num", "+1 308,99 €", 120), ("p", "é quanto a proposta B custa a mais, apesar da taxa mais baixa.", 42)],
], ("Compara o total, não só a taxa.", "Calculadora de crédito habitação"))
add("20261221v1", "09:45", "video", "FINE: a taxa mais baixa nem sempre é a mais barata",
    "Info Imobiliária, «Como ler a FINE do crédito habitação e comparar propostas» (19/12/2026). Exemplo calculado por nós.", [
    "A taxa mais baixa nem sempre é a proposta mais barata.",
    "Exemplo: crédito de 150 000 €, 30 anos, taxa fixa.",
    "A: TAN de 3,40% e 600 € de comissões. Prestação de 665,22 €. Total de 240 079,87 €.",
    "B: TAN de 3,10%, com produtos de 30 € por mês. Prestação de 640,52 €. Total de 241 388,86 €.",
    "A proposta B sai 1 308,99 € mais cara. Compara o montante total a reembolsar e a TAEG."],
    ["créditohabitação", "FINE", "TAEG", "comprarcasa", "infoimobiliária"], False,
    "Taxa mais baixa, proposta mais cara? A conta com a FINE")

D["20261221v2"] = V("Pergunta", "PERGUNTA DA SEMANA · VENDER", "Fonte: Info Imobiliária, «Vender casa arrendada» (17/12/2026). Informação geral.", [
    [("h", "Vender casa arrendada: quanto tempo tem o inquilino?", 68)],
    [("card", "QUANDO HÁ PREFERÊNCIA", "Se o contrato de arrendamento tem mais de dois anos, o inquilino pode comprar pelo mesmo preço e condições.")],
    [("card", "30 DIAS", "É o prazo para responder, contado do dia em que recebe a carta registada com aviso de receção.")],
    [("card", "EXEMPLO", "Carta recebida a 11 de janeiro de 2027: o prazo termina a 10 de fevereiro de 2027.")],
    [("pn", "A carta tem de dizer o preço, as condições e quem compra.", 48)],
], ("Envia sempre a carta.", "Como vender casa, passo a passo"))
add("20261221v2", "14:00", "video", "Vender casa arrendada: 30 dias para o inquilino responder",
    "Info Imobiliária, «Vender casa arrendada: o inquilino tem direito de preferência?» (17/12/2026), com o artigo 1091.º do Código Civil. Exemplo calculado por nós.", [
    "Vender casa arrendada? O inquilino pode ter direito de preferência.",
    "Existe se o contrato de arrendamento tem mais de dois anos.",
    "Tens de lhe oferecer a casa pelo mesmo preço e nas mesmas condições.",
    "Ele tem 30 dias para responder, contados da receção da carta registada.",
    "Exemplo: carta recebida a 11 de janeiro de 2027, prazo até 10 de fevereiro de 2027."],
    ["vendercasa", "arrendamento", "direitodepreferência", "imobiliário", "infoimobiliária"], True,
    "Vender casa arrendada: o inquilino tem 30 dias para responder")

D["20261221v3"] = V("Conta", "A CONTA DA SEMANA · CASA E VIDA", "Exemplo calculado. Estimativa da Ekonomista (2023) usada no artigo do site.", [
    [("h", "Trocar as janelas compensa?", 84), ("p", "Casa com 5 janelas e 9 m².", 46)],
    [("card", "ANTES", "Alumínio sem corte térmico, de correr, vidro simples. Climatização: cerca de 325 € por ano.")],
    [("card", "DEPOIS", "Classe A, corte térmico, oscilobatente, vidro duplo. Cerca de 116 € por ano.")],
    [("num", "209 € por ano", 100), ("p", "de poupança estimada, cerca de 64%.", 44)],
    [("pair", ("OBRA DE 3 000 €", "14,4 anos"), ("OBRA DE 7 000 €", "33,5 anos"))],
], ("Pede orçamentos com a etiqueta CLASSE+.", "Mais dicas no site"))
add("20261221v3", "20:30", "video", "Janelas: em quantos anos se paga a troca",
    "Info Imobiliária, «Janelas eficientes: como escolher e quando compensa trocar as janelas de casa» (15/12/2026). Exemplo calculado por nós.", [
    "Trocar as janelas compensa? Depende do orçamento.",
    "Caso estimado: casa com 5 janelas e 9 m², de 325 € para 116 € de climatização por ano.",
    "Poupança de 209 € por ano, cerca de 64%.",
    "Obra de 3 000 €: 14,4 anos para recuperar. De 5 000 €: 23,9 anos. De 7 000 €: 33,5 anos.",
    "O ganho vem sobretudo em conforto e menos ruído."],
    ["janelas", "eficiênciaenergética", "casaevida", "dicasdecasa", "infoimobiliária"], False,
    "Trocar as janelas compensa? A conta em anos")

D["20261221c"] = C("Guia", "GUIA · CRÉDITO", "O QUE VER NA FINE", "Fonte: Info Imobiliária, «Como ler a FINE» (19/12/2026), com o Banco de Portugal. Informação geral.", [
    [("h", "Como ler a FINE do crédito habitação", 74), ("p", "A ficha que compara propostas.", 46)],
    [("card", "QUANDO RECEBES", "Na simulação e quando o crédito é aprovado, com a minuta do contrato.")],
    [("card", "O QUE VER PRIMEIRO", "O montante total a reembolsar e a TAEG. Só depois a taxa de juro.")],
    [("card", "OS PRAZOS", "A proposta vale pelo menos 30 dias. Nos primeiros 7 não a podes aceitar.")],
    END("Pede a FINE a três bancos, com os mesmos dados."),
])
add("20261221c", "11:15", "carrossel", "FINE: o que ver e que prazos tens", "Info Imobiliária, «Como ler a FINE do crédito habitação e comparar propostas» (19/12/2026), com o Decreto-Lei n.º 74-A/2017 e a Instrução n.º 19/2017 do Banco de Portugal.", [
    "Como ler a FINE do crédito habitação.",
    "O banco entrega-a na simulação e quando aprova o crédito, com a minuta do contrato.",
    "Vê primeiro o montante total a reembolsar e a TAEG. Depois, a taxa de juro.",
    "A proposta vale, no mínimo, 30 dias. Nos primeiros 7 dias não a podes aceitar.",
    "Pede a FINE a pelo menos três bancos, com o mesmo montante, prazo e tipo de taxa."],
    ["créditohabitação", "FINE", "comprarcasa", "imobiliário", "infoimobiliária"], False)

D["20261221i"] = I("Dado", "O DADO · IMPOSTOS", "Fonte: Info Imobiliária, «Imposto do Selo em heranças e doações de casa» (16/12/2026). Exemplo calculado por nós.", [
    ("h", "Casa com VPT de 180 000 € para um filho", 72), ("pair", ("HERANÇA", "0 €"), ("DOAÇÃO EM VIDA", "1 440 €")),
    ("pn", "Na herança, o filho está isento de Imposto do Selo. Na doação paga 0,8% do VPT.", 44), ("p", "Tens de declarar a herança às Finanças mesmo assim.", 38)])
add("20261221i", "16:45", "imagem", "Selo: herança isenta, doação a 0,8%", "Info Imobiliária, «Imposto do Selo em heranças e doações de casa: quem paga e quem está isento» (16/12/2026). Exemplo calculado por nós.", [
    "Casa com VPT de 180 000 € para um filho.",
    "Herança: isento de Imposto do Selo. 0 €.",
    "Doação em vida: 0,8% do VPT. 1 440 €.",
    "A herança tem de ser participada às Finanças, mesmo isenta."],
    ["impostodoselo", "herança", "doação", "imobiliário", "infoimobiliária"])

# ================= TER 22/12 =================
D["20261222v1"] = V("Notícia", "NOTÍCIA · CRÉDITO", "Fonte: Doutor Finanças e Forbes Portugal, 17/12/2026. Exemplo da Doutor Finanças.", [
    [("h", "BCE sobe a taxa de depósito para 2,75%", 76), ("p", "Decisão de 17 de dezembro.", 46)],
    [("card", "A DECISÃO", "Subida de 0,25 pontos percentuais, a terceira de 2026. A taxa de depósito passa de 2,50% para 2,75%.")],
    [("card", "O EXEMPLO", "Crédito de 150 000 €, 30 anos, spread de 1% e Euribor a 6 meses: a prestação sobe de 707,50 € para 729,15 €.")],
    [("num", "+21,65 €", 130), ("p", "por mês, cerca de 259,80 € em 12 meses.", 44)],
    [("pn", "A prestação só muda na data de revisão do teu contrato.", 48)],
], ("Vê a data da tua próxima revisão.", "Calculadora de crédito habitação"))
add("20261222v1", "10:30", "video", "BCE sobe para 2,75%: +21,65 € na prestação de exemplo",
    "Doutor Finanças e Forbes Portugal (17/12/2026), com DECO PROteste. Exemplo da Doutor Finanças.", [
    "O BCE subiu a taxa de depósito de 2,50% para 2,75%, a 17 de dezembro.",
    "É a terceira subida de 2026.",
    "Exemplo: 150 000 €, 30 anos, spread de 1% e Euribor a 6 meses.",
    "A prestação passa de 707,50 € para 729,15 €. Mais 21,65 € por mês.",
    "A prestação só muda na data de revisão do teu contrato."],
    ["BCE", "euribor", "créditohabitação", "juros", "infoimobiliária"], False,
    "BCE sobe os juros para 2,75%: quanto sobe a prestação")

D["20261222v2"] = V("Passo a passo", "PASSO A PASSO · ARRENDAR", "Fonte: Info Imobiliária, «Como terminar o contrato de arrendamento como inquilino» (13/12/2026).", [
    [("h", "Queres sair da casa arrendada? Conta os dias", 72), ("p", "Contrato de 12 meses a começar a 1 de fevereiro de 2027.", 40)],
    [("card", "1/3 DO PRAZO", "Só podes denunciar depois de passar um terço do prazo: 4 meses, ou seja, a partir de 1 de junho de 2027.")],
    [("card", "120 DIAS", "É o aviso para contratos de um ano ou mais. Se enviares a carta a 1 de junho, completa-se a 29 de setembro.")],
    [("card", "A SAÍDA", "Produz efeitos a 30 de setembro de 2027, no fim do mês.")],
    [("pn", "Carta registada com aviso de receção. O e-mail sozinho não chega.", 48)],
], ("Envia com alguns dias de folga.", "Calculadora arrendar ou comprar"))
add("20261222v2", "13:15", "video", "Terminar o contrato de arrendamento: a conta das datas",
    "Info Imobiliária, «Como terminar o contrato de arrendamento como inquilino: prazos e aviso» (13/12/2026), com os artigos 1098.º e 1100.º do Código Civil. Exemplo calculado por nós.", [
    "Queres sair da casa arrendada? Conta os dias.",
    "Exemplo: contrato de 12 meses a começar a 1 de fevereiro de 2027.",
    "Só podes denunciar depois de um terço do prazo: a partir de 1 de junho de 2027.",
    "Num contrato de um ano ou mais, o aviso é de 120 dias.",
    "Carta enviada a 1 de junho: a saída produz efeitos a 30 de setembro de 2027."],
    ["arrendamento", "inquilino", "contratodearrendamento", "imobiliário", "infoimobiliária"], True,
    "Terminar o contrato de arrendamento: prazos e aviso, com um exemplo")

D["20261222v3"] = V("Conta", "A CONTA DA SEMANA · COMPRAR", "Exemplo calculado. Casa de 300 000 € em planta, com fases ilustrativas.", [
    [("h", "Casa em planta: quanto pagas antes de a casa existir?", 66)],
    [("card", "O SINAL", "20% na assinatura do contrato-promessa: 60 000 €.")],
    [("card", "OS REFORÇOS", "10% quando as fundações estão concluídas e 10% quando a estrutura está concluída: 30 000 € cada.")],
    [("pair", ("JÁ ENTREGASTE", "120 000 €"), ("FALTAM NA ESCRITURA", "180 000 €"))],
    [("num", "40%", 150), ("p", "do preço pago antes de teres a casa.", 44)],
], ("Liga cada reforço à obra feita.", "Como comprar casa, passo a passo"))
add("20261222v3", "19:45", "video", "Casa em planta: 120 000 € pagos antes de a casa existir",
    "Info Imobiliária, «Comprar casa em planta: o que exigir no contrato antes de pagar o sinal» (12/12/2026), com a DECO PROteste. Exemplo calculado por nós, com fases ilustrativas.", [
    "Casa em planta de 300 000 €: quanto pagas antes de ela existir?",
    "Sinal de 20% na assinatura: 60 000 €.",
    "Dois reforços de 10%: 30 000 € com as fundações e 30 000 € com a estrutura.",
    "Já entregaste 120 000 €, 40% do preço.",
    "Escreve no contrato que cada reforço depende da obra feita."],
    ["casaemplanta", "CPCV", "comprarcasa", "imobiliário", "infoimobiliária"], True,
    "Casa em planta: quanto pagas antes de a casa existir")

D["20261222c"] = C("Guia", "GUIA · VENDER", "PREFERÊNCIA DO INQUILINO", "Fonte: Info Imobiliária, «Vender casa arrendada» (17/12/2026), com o Código Civil. Informação geral.", [
    [("h", "Vender casa arrendada: o que fazer", 76), ("p", "O direito de preferência do inquilino.", 46)],
    [("card", "QUANDO EXISTE", "Contrato com mais de dois anos. Não se aplica a doação, herança ou permuta.")],
    [("card", "COMO SE AVISA", "Carta registada com aviso de receção, com o preço, as condições e a identificação do comprador.")],
    [("card", "SE FALHARES", "O inquilino pode propor uma ação no prazo de seis meses e o comprador pode perder a casa.")],
    END("Guarda sempre o aviso de receção."),
])
add("20261222c", "12:00", "carrossel", "Vender casa arrendada: o direito de preferência", "Info Imobiliária, «Vender casa arrendada: o inquilino tem direito de preferência?» (17/12/2026), com o artigo 1091.º do Código Civil e a Lei n.º 64/2018.", [
    "Vender casa arrendada: o que tens de fazer.",
    "O inquilino tem preferência se o contrato tem mais de dois anos.",
    "Avisa-o por carta registada com aviso de receção, com o preço, as condições e quem compra.",
    "Se falhares, ele pode propor uma ação em seis meses e o comprador pode perder a casa.",
    "Guarda o aviso de receção."],
    ["vendercasa", "arrendamento", "inquilino", "senhorio", "infoimobiliária"])

D["20261222i"] = I("Dado", "O DADO · CRÉDITO", "Fonte: Info Imobiliária, «Como ler a FINE» (19/12/2026), com o Banco de Portugal.", [
    ("h", "Quanto tempo vale a proposta do banco?", 76), ("num", "30 dias", 130),
    ("pn", "É o mínimo em que o banco fica vinculado à proposta da FINE.", 44), ("p", "Nos primeiros 7 dias não a podes aceitar: é o tempo de reflexão.", 38)])
add("20261222i", "15:30", "imagem", "FINE: 30 dias de validade e 7 de reflexão", "Info Imobiliária, «Como ler a FINE do crédito habitação e comparar propostas» (19/12/2026), com o Banco de Portugal.", [
    "Quanto tempo vale a proposta do banco?",
    "Pelo menos 30 dias.",
    "Nos primeiros 7 dias não a podes aceitar. É o tempo de reflexão.",
    "Confirma com o banco a data exata de validade."],
    ["créditohabitação", "FINE", "comprarcasa", "imobiliário", "infoimobiliária"], False)

# ================= TER 23/12 =================
D["20261223v1"] = V("Notícia", "NOTÍCIA · IMPOSTOS", "Fonte: Info Imobiliária, «IMT Jovem» (15/12/2026), com idealista/news (9/12/2026).", [
    [("h", "IMT Jovem: mudar de emprego a mais de 100 km", 74), ("p", "O Governo esclareceu: não perdes a isenção.", 44)],
    [("card", "O DESPACHO", "Assinado a 4 de dezembro: a mudança de local de trabalho não depende de manteres o mesmo empregador.")],
    [("card", "AS CONDIÇÕES", "Compra até aos 35 anos, novo local de trabalho a mais de 100 km e casa exclusivamente para habitação.")],
    [("card", "O QUE ESTÁ EM JOGO", "Casa de 250 000 €: IMT de 7 042,04 € e Selo de 2 000 €. Total: 9 042,04 €.")],
    [("pn", "O prazo de seis anos continua a contar.", 50)],
], ("Guarda o contrato e a prova da distância.", "Calculadora do IMT"))
add("20261223v1", "09:15", "video", "IMT Jovem: mudar de emprego a mais de 100 km",
    "Info Imobiliária, «IMT Jovem: mudar de emprego para mais de 100 km não te faz perder a isenção» (15/12/2026), com idealista/news (9/12/2026). Exemplo calculado por nós.", [
    "IMT Jovem: mudar de emprego a mais de 100 km não te faz perder a isenção.",
    "O despacho do Governo foi assinado a 4 de dezembro.",
    "Mantêm-se as condições: compra até aos 35 anos, mais de 100 km e casa só para habitação.",
    "Numa casa de 250 000 €, estariam em causa 7 042,04 € de IMT e 2 000 € de Selo.",
    "O prazo de seis anos continua a contar."],
    ["IMTjovem", "IMT", "comprarcasa", "jovens", "infoimobiliária"], True,
    "IMT Jovem: mudar de emprego a mais de 100 km não faz perder a isenção")

D["20261223v2"] = V("Conta", "A CONTA DA SEMANA · CRÉDITO", "Exemplo calculado por nós a partir do Banco de Portugal. Prestação de 650 €, juros de 4,5%.", [
    [("h", "Quanto custa falhar uma prestação?", 80), ("p", "Prestação de 650 € e taxa de 4,5%.", 46)],
    [("card", "OS JUROS DE MORA", "Taxa de 7,5%: os 4,5% do contrato mais, no máximo, 3 pontos percentuais.")],
    [("card", "A COMISSÃO", "4% da prestação, uma vez por prestação em falta: 26 €.")],
    [("pair", ("ATRASO DE 15 DIAS", "28,03 €"), ("ATRASO DE 90 DIAS", "38,19 €"))],
    [("pn", "O risco maior não são estes euros: é o que vem a seguir. Fala com o banco logo no início.", 44)],
], ("Avisa o banco antes de falhar.", "Calculadora de crédito habitação"))
add("20261223v2", "14:30", "video", "Prestação em atraso: quanto custa 15 ou 90 dias",
    "Info Imobiliária, «Prestação da casa em atraso: o que acontece e o que o banco pode cobrar» (11/12/2026), com o Banco de Portugal. Exemplo calculado por nós.", [
    "Quanto custa falhar uma prestação do crédito habitação?",
    "Exemplo: prestação de 650 € e taxa do contrato de 4,5%.",
    "Os juros de mora têm uma sobretaxa máxima de 3 pontos, por isso 7,5%.",
    "A comissão é de 4% da prestação em falta: 26 €.",
    "Com 15 dias de atraso são 28,03 €. Com 90 dias, 38,19 €. Avisa o banco logo no início."],
    ["créditohabitação", "PERSI", "prestaçãoematraso", "imobiliário", "infoimobiliária"], True,
    "Prestação do crédito em atraso: quanto custa e o que fazer")

D["20261223v3"] = V("A ou B", "A OU B · ARRENDAR OU COMPRAR", "Fonte: idealista/news (9/12/2026), via Info Imobiliária (15/12/2026). Média nacional de um T2.", [
    [("h", "Comprar ou arrendar um T2?", 90), ("p", "Dados do 3.º trimestre de 2026.", 46)],
    [("pair", ("PRESTAÇÃO MÉDIA", "1 205 €"), ("RENDA MÉDIA", "1 431 €"))],
    [("card", "A DIFERENÇA", "Comprar sai cerca de 16% mais barato por mês, em média nacional.")],
    [("card", "O SENÃO", "Cerca de 62 717 € de poupanças para a entrada e as despesas.")],
    [("pn", "Simulação a 30 anos, taxa fixa de 3,03% e financiamento de 90%.", 44)],
], ("Faz a conta do teu caso.", "Calculadora arrendar ou comprar"))
add("20261223v3", "21:00", "video", "Comprar ou arrendar um T2: 1 205 € contra 1 431 €",
    "idealista/news (9/12/2026), via Info Imobiliária, «Comprar casa sai 16% mais barato do que arrendar» (15/12/2026).", [
    "Comprar ou arrendar um T2?",
    "Em média nacional, a prestação é de 1 205 € e a renda de 1 431 €.",
    "Comprar sai cerca de 16% mais barato por mês.",
    "Mas precisas de cerca de 62 717 € de poupanças para a entrada e as despesas.",
    "Simulação do idealista: 30 anos, taxa fixa de 3,03% e 90% de financiamento."],
    ["arrendarouacomprar", "comprarcasa", "rendas", "créditohabitação", "infoimobiliária"], False,
    "Comprar ou arrendar um T2? 1 205 € de prestação contra 1 431 € de renda")

D["20261223c"] = C("Passo a passo", "PASSO A PASSO · IMPOSTOS", "HERANÇA E IMPOSTO DO SELO", "Fonte: Info Imobiliária, «Imposto do Selo em heranças e doações de casa» (16/12/2026). Informação geral.", [
    [("h", "Herdaste uma casa? Os passos", 82), ("p", "Mesmo isento, tens prazos.", 46)],
    [("card", "QUEM ESTÁ ISENTO", "Cônjuge, filhos, netos, pais e avós. Irmãos, sobrinhos e outros pagam 10%.")],
    [("card", "O PRAZO", "O cabeça de casal entrega a participação até ao fim do terceiro mês seguinte ao óbito. Óbito a 10 de dezembro de 2026: até 31 de março de 2027.")],
    [("card", "O VALOR", "O imposto incide sobre o VPT da caderneta predial e não sobre o preço de mercado.")],
    END("Se o imposto passar 1 000 €, podes pagar em prestações."),
])
add("20261223c", "11:45", "carrossel", "Herança de casa: quem está isento e que prazos tens", "Info Imobiliária, «Imposto do Selo em heranças e doações de casa: quem paga e quem está isento» (16/12/2026). Exemplo de prazo calculado por nós.", [
    "Herdaste uma casa? Mesmo isento, tens prazos.",
    "Estão isentos o cônjuge, os filhos, os netos, os pais e os avós. Irmãos e sobrinhos pagam 10%.",
    "O cabeça de casal entrega a participação até ao fim do terceiro mês seguinte ao óbito.",
    "Óbito a 10 de dezembro de 2026: prazo até 31 de março de 2027.",
    "O imposto incide sobre o VPT. Acima de 1 000 €, podes pagar em até 10 prestações."],
    ["herança", "impostodoselo", "VPT", "imobiliário", "infoimobiliária"])

D["20261223i"] = I("Dado", "O DADO · CASA E VIDA", "Fonte: Info Imobiliária, «Janelas eficientes» (15/12/2026), com a ADENE e a DECO PROteste.", [
    ("h", "Etiqueta CLASSE+ das janelas", 76), ("pair", ("DE", "F"), ("ATÉ", "A+")),
    ("pn", "É voluntária, mas permite comparar orçamentos em pé de igualdade.", 44), ("p", "Pede ainda o Uw (a DECO PROteste aconselha menos de 2 W/m²K).", 38)])
add("20261223i", "17:15", "imagem", "Janelas: etiqueta CLASSE+ de F a A+", "Info Imobiliária, «Janelas eficientes: como escolher e quando compensa trocar as janelas de casa» (15/12/2026), com a ADENE e a DECO PROteste.", [
    "Vais trocar as janelas? Pede a etiqueta CLASSE+.",
    "A escala vai de F (menos eficiente) a A+ (mais eficiente).",
    "É voluntária, mas permite comparar orçamentos em pé de igualdade.",
    "Pede também o Uw. A DECO PROteste aconselha menos de 2 W/m²K."],
    ["janelas", "eficiênciaenergética", "casaevida", "dicasdecasa", "infoimobiliária"], False)

# ================= QUA 24/12 =================
D["20261224v1"] = V("Conta", "A CONTA DA SEMANA · MERCADO", "Exemplo calculado. Preço médio pedido de novembro de 2026 (idealista).", [
    [("h", "Apartamento de 80 m² ao preço médio pedido", 72), ("p", "3 273 € por metro quadrado.", 46)],
    [("card", "O PREÇO PEDIDO", "80 × 3 273 € = 261 840 €.")],
    [("card", "HÁ UM ANO", "Com o preço por m² 6,8% mais baixo, o mesmo apartamento custaria cerca de 245 169 €: menos 16 671 €.")],
    [("card", "A ENTRADA", "Com financiamento de 90%, a entrada seria de cerca de 26 184 €, sem impostos nem despesas.")],
    [("pn", "São preços de anúncio, não de escritura. O banco pode avaliar abaixo.", 46)],
], ("Confirma quanto o banco avalia.", "Calculadora de custos de aquisição"))
add("20261224v1", "10:00", "video", "Preço pedido: apartamento de 80 m² a 3 273 €/m²",
    "idealista, via Info Imobiliária, «Preço pedido das casas sobe para 3.273 €/m² em novembro» (7/12/2026). Exemplo calculado por nós.", [
    "O preço médio pedido chegou aos 3 273 € por m² em novembro, um novo máximo.",
    "Um apartamento de 80 m² a esse preço: 261 840 €.",
    "Com o preço por m² 6,8% mais baixo, como há um ano, seriam cerca de 245 169 €.",
    "São preços de anúncio, não de escritura. O banco pode avaliar abaixo.",
    "Com financiamento de 90%, a entrada seria de cerca de 26 184 €."],
    ["preçodascasas", "idealista", "mercadoimobiliário", "comprarcasa", "infoimobiliária"], True,
    "Preço pedido a 3 273 €/m²: quanto custa um apartamento de 80 m²")

D["20261224v2"] = V("Passo a passo", "PASSO A PASSO · IMPOSTOS", "Fonte: Info Imobiliária, «Imposto do Selo em heranças e doações» (16/12/2026). Exemplo calculado por nós.", [
    [("h", "Herança ou doação para um sobrinho?", 80), ("p", "Casa com VPT de 180 000 €.", 46)],
    [("card", "HERANÇA", "O sobrinho paga 10% sobre o VPT: 18 000 €.")],
    [("card", "DOAÇÃO", "Paga 10% mais 0,8% do imóvel: 19 440 €.")],
    [("card", "EM PRESTAÇÕES", "Acima de 1 000 €, até 10 prestações de, no mínimo, 200 €. Os 19 440 € dariam 10 prestações de 1 944 €.")],
    [("pn", "A decisão não deve depender só do imposto.", 50)],
], ("Pede ajuda a um advogado ou solicitador.", "Mais dicas no site"))
add("20261224v2", "13:45", "video", "Casa para um sobrinho: herança a 10% ou doação a 10,8%",
    "Info Imobiliária, «Imposto do Selo em heranças e doações de casa: quem paga e quem está isento» (16/12/2026). Exemplo calculado por nós.", [
    "Casa com VPT de 180 000 € para um sobrinho.",
    "Herança: 10% sobre o VPT. 18 000 €.",
    "Doação: 10% mais 0,8% do imóvel. 19 440 €.",
    "Acima de 1 000 €, podes pagar em até 10 prestações de, pelo menos, 200 €.",
    "Os 19 440 € dariam 10 prestações de 1 944 €."],
    ["impostodoselo", "herança", "doação", "imobiliário", "infoimobiliária"], True,
    "Casa para um sobrinho: herança ou doação, quanto Selo se paga")

D["20261224v3"] = V("Conta", "A CONTA DA SEMANA · ARRENDAR", "Exemplo calculado. Rendas de 2026, declaradas em 2027, limite geral de 900 €.", [
    [("h", "Inquilino: quanto podes deduzir no IRS?", 80), ("p", "15% das rendas pagas, até ao limite do ano.", 44)],
    [("card", "RENDA DE 450 €", "5 400 € por ano. 15% são 810 €, abaixo do teto: deduzes 810 €.")],
    [("card", "RENDA DE 600 €", "7 200 € por ano. 15% são 1 080 €, mas o teto é 900 €: deduzes 900 €.")],
    [("card", "OS LIMITES", "900 € nas rendas de 2026 e 1 000 € a partir das rendas de 2027.")],
    [("pn", "O contrato tem de estar registado e o senhorio tem de comunicar as rendas.", 46)],
], ("Confirma no Portal das Finanças.", "Calculadora arrendar ou comprar"))
add("20261224v3", "19:30", "video", "Inquilino: dedução das rendas no IRS, 15% até ao teto",
    "Info Imobiliária, «Dedução das rendas no IRS: quanto podes deduzir como inquilino» (20/12/2026). Exemplo calculado por nós.", [
    "Inquilino: deduzes 15% das rendas ao IRS, até um limite anual.",
    "Rendas de 2026, declaradas em 2027: limite de 900 €. A partir das rendas de 2027, 1 000 €.",
    "Renda de 450 €: 15% de 5 400 € são 810 €. Deduzes 810 €.",
    "Renda de 600 €: 15% de 7 200 € são 1 080 €, mas o teto é 900 €.",
    "O contrato tem de estar registado e o senhorio tem de comunicar as rendas."],
    ["IRS", "arrendamento", "inquilino", "rendas", "infoimobiliária"], True,
    "Inquilino: quanto podes deduzir das rendas no IRS")

D["20261224c"] = C("Guia", "GUIA · ARRENDAR", "OS PRAZOS DO INQUILINO", "Fonte: Info Imobiliária, «Como terminar o contrato de arrendamento como inquilino» (13/12/2026). Informação geral.", [
    [("h", "Contrato de arrendamento: que aviso dás?", 74), ("p", "Os prazos para o inquilino sair.", 46)],
    [("card", "OPOSIÇÃO À RENOVAÇÃO", "Contrato de 6 anos ou mais: 120 dias. De 1 a menos de 6 anos: 90 dias. De 6 meses a menos de 1 ano: 60 dias.")],
    [("card", "DENÚNCIA", "Depois de um terço do prazo: 120 dias se o contrato tem 1 ano ou mais, 60 dias se tem menos.")],
    [("card", "SEM PRAZO", "Depois de 6 meses de duração: 120 dias (um ano ou mais) ou 60 dias (até um ano).")],
    END("Carta registada com aviso de receção."),
])
add("20261224c", "12:30", "carrossel", "Contrato de arrendamento: os prazos de aviso do inquilino", "Info Imobiliária, «Como terminar o contrato de arrendamento como inquilino: prazos e aviso» (13/12/2026), com os artigos 1098.º e 1100.º do Código Civil.", [
    "Contrato de arrendamento: que aviso tens de dar?",
    "Não renovar um contrato de 6 anos ou mais: 120 dias. De 1 a menos de 6 anos: 90 dias.",
    "Denunciar depois de um terço do prazo: 120 dias se o contrato tem um ano ou mais.",
    "Contrato sem prazo: depois de 6 meses, 120 dias (um ano ou mais) ou 60 dias.",
    "Comunica por carta registada com aviso de receção."],
    ["arrendamento", "inquilino", "contratodearrendamento", "imobiliário", "infoimobiliária"])

D["20261224i"] = I("Dado", "O DADO · CRÉDITO", "Fonte: Doutor Finanças, 17/12/2026. Euribor a 3 meses revê a cada 3, a 6 a cada 6, a 12 a cada 12.", [
    ("h", "Quando sobe a tua prestação?", 84), ("pn", "Só na data de revisão do contrato.", 50),
    ("pair", ("EURIBOR 3 MESES", "de 3 em 3"), ("EURIBOR 6 MESES", "de 6 em 6")), ("p", "Na de 12 meses, a revisão é anual. Vê a data no teu contrato.", 38)])
add("20261224i", "16:00", "imagem", "Euribor: a prestação só muda na revisão", "Doutor Finanças (17/12/2026).", [
    "Quando sobe a tua prestação depois de o BCE subir os juros?",
    "Só na data de revisão do contrato.",
    "Euribor a 3 meses: revisão a cada 3 meses. A 6 meses: a cada 6. A 12 meses: a cada 12.",
    "Vê a data no teu contrato."],
    ["euribor", "BCE", "créditohabitação", "prestação", "infoimobiliária"], False)

# ================= QUI 25/12 =================
D["20261225v1"] = V("Notícia", "O QUE MUDA · ARRENDAR", "Fonte: Info Imobiliária, 9/12/2026, com o ECO. Ainda há dúvidas sobre 2027.", [
    [("h", "IRS das rendas a 10% em 2027: o que se sabe", 72), ("p", "Há dúvidas sobre quem a mantém.", 46)],
    [("card", "HOJE", "Rendas moderadas, até 2 300 €: taxa de 10% em vez de 25%, desde maio de 2026.")],
    [("card", "O OE2027", "Segundo o ECO, revoga a norma que garantia os 10% até 31 de dezembro de 2029.")],
    [("card", "A LEITURA DOS FISCALISTAS", "Quem já beneficia antes de 1 de janeiro de 2027 poderá manter a taxa até ao fim de 2029. É uma leitura, não uma garantia.")],
    [("card", "A CONTA", "Renda de 800 € por mês: 960 € de IRS a 10%, 2 400 € a 25%.")],
], ("Confirma com um contabilista.", "Como comunicar o contrato às Finanças"))
add("20261225v1", "11:00", "video", "IRS das rendas a 10%: o que se sabe para 2027",
    "Info Imobiliária, «IRS das rendas a 10%: o OE2027 revoga a taxa até 2029» (9/12/2026), com o ECO (8/12/2026). Exemplo calculado por nós.", [
    "IRS das rendas a 10% em 2027: há dúvidas.",
    "Hoje, as rendas moderadas, até 2 300 €, têm taxa de 10% em vez de 25%.",
    "Segundo o ECO, o OE2027 revoga a norma que a garantia até 2029.",
    "Fiscalistas admitem que quem já beneficia antes de 1 de janeiro de 2027 a mantenha. É uma leitura, não uma garantia.",
    "Exemplo: renda de 800 € por mês. 960 € de IRS a 10%, 2 400 € a 25%."],
    ["IRS", "rendas", "senhorios", "OE2027", "infoimobiliária"], True,
    "IRS das rendas a 10% em 2027: o que se sabe e o que não se sabe")

D["20261225v2"] = V("Erro comum", "ERRO COMUM · COMPRAR", "Fonte: Info Imobiliária, «Comprar casa em planta» (12/12/2026), com a DECO PROteste.", [
    [("h", "Comprar em planta com um caderno de encargos vago", 70)],
    [("card", "O ERRO", "Aceitar referências como «caixilharia tipo x» ou «pavimento de qualidade».")],
    [("card", "O RISCO", "Sem marcas, modelos e referências, a casa pode ficar diferente do que imaginaste.")],
    [("card", "EXIGE", "Um anexo com artigos, marcas, modelos, referências e métodos de aplicação, mais plano de trabalhos e data de entrega.")],
    [("pn", "Pede ainda penalizações por atraso escritas no contrato.", 48)],
], ("Escreve tudo no contrato.", "Como comprar casa, passo a passo"))
add("20261225v2", "15:00", "video", "Erro comum: caderno de encargos vago na casa em planta",
    "Info Imobiliária, «Comprar casa em planta: o que exigir no contrato antes de pagar o sinal» (12/12/2026), com a DECO PROteste.", [
    "Erro comum: aceitar um caderno de encargos vago na casa em planta.",
    "Referências como «caixilharia tipo x» não te protegem.",
    "Exige um anexo com artigos, marcas, modelos, referências e métodos de aplicação.",
    "Pede também um plano de trabalhos e uma data de entrega clara.",
    "E penalizações escritas para os atrasos."],
    ["casaemplanta", "CPCV", "comprarcasa", "errocomum", "infoimobiliária"], True,
    "Erro comum ao comprar casa em planta: o caderno de encargos vago")

D["20261225v3"] = V("Conta", "A CONTA DA SEMANA · MERCADO", "Fonte: Banco de Portugal, via Info Imobiliária (7/12/2026). Exemplo hipotético calculado por nós.", [
    [("h", "Desde 2017: casas +140% e rendas +114%", 74), ("p", "Valor mediano por m², até ao 2.º trimestre de 2026.", 42)],
    [("card", "A CASA", "Uma casa de 100 000 € em 2017, a acompanhar a mediana, valeria hoje 240 000 €.")],
    [("card", "A RENDA", "Uma renda de 500 € em 2017 seria hoje de 1 070 €.")],
    [("num", "+6 840 €", 130), ("p", "por ano na renda, só pela subida mediana.", 44)],
    [("pn", "Em 188 de 287 municípios, os preços de venda mais do que duplicaram.", 46)],
], ("Compara a tua zona, não a média.", "Calculadora arrendar ou comprar"))
add("20261225v3", "20:15", "video", "Casas +140% e rendas +114% desde 2017",
    "Banco de Portugal, via Jornal Económico (20/11/2026) e Info Imobiliária (7/12/2026). Exemplo hipotético calculado por nós.", [
    "Desde 2017, o valor mediano das casas vendidas subiu 140% e o das rendas 114%.",
    "Os dados do Banco de Portugal vão até ao 2.º trimestre de 2026.",
    "Em 188 de 287 municípios, os preços de venda mais do que duplicaram.",
    "Exemplo hipotético: uma casa de 100 000 € valeria 240 000 €. Uma renda de 500 € seria 1 070 €.",
    "A subida foi muito desigual no território."],
    ["bancodeportugal", "preçodascasas", "rendas", "mercadoimobiliário", "infoimobiliária"], False,
    "Casas +140% e rendas +114% desde 2017, segundo o Banco de Portugal")

D["20261225c"] = C("Guia", "GUIA · COMPRAR", "CASA EM PLANTA", "Fonte: Info Imobiliária, «Comprar casa em planta» (12/12/2026), com a DECO PROteste. Informação geral.", [
    [("h", "Comprar casa em planta: o que exigir", 76), ("p", "Antes de pagar o sinal.", 46)],
    [("card", "AS 4 COISAS", "Licença verificada, caderno de encargos detalhado, prazo de entrega com penalização e reforços ligados à obra.")],
    [("card", "O RISCO", "Pagas antes de a casa existir. Em Portugal não é habitual haver seguro que garanta o dinheiro entregue.")],
    [("card", "O CPCV", "Tem de ser escrito, com assinaturas reconhecidas presencialmente e certificação da licença.")],
    END("Pede a um advogado que reveja o contrato."),
])
add("20261225c", "13:00", "carrossel", "Casa em planta: o que exigir no contrato", "Info Imobiliária, «Comprar casa em planta: o que exigir no contrato antes de pagar o sinal» (12/12/2026), com a DECO PROteste e a Caixa Geral de Depósitos.", [
    "Comprar casa em planta: o que exigir antes de pagar o sinal.",
    "Quatro coisas: licença verificada, caderno de encargos detalhado, prazo de entrega com penalização e reforços ligados à obra.",
    "Em Portugal não é habitual haver seguro que garanta o dinheiro que entregas.",
    "O contrato-promessa tem de ser escrito, com assinaturas reconhecidas presencialmente.",
    "Pede a um advogado que reveja o contrato."],
    ["casaemplanta", "CPCV", "comprarcasa", "imobiliário", "infoimobiliária"])

D["20261225i"] = I("Dado", "O DADO · CRÉDITO", "Fonte: Banco de Portugal, via Info Imobiliária (9/12/2026). Média de todos os contratos em vigor.", [
    ("h", "Prestação média do crédito à habitação", 74), ("num", "455 €", 150),
    ("pn", "Em outubro: o valor mais alto da série, a subir há 14 meses seguidos.", 44), ("p", "É uma média: a tua depende do capital, do prazo, do spread e do tipo de taxa.", 38)])
add("20261225i", "17:30", "imagem", "Prestação média do crédito: 455 €", "Banco de Portugal, via Info Imobiliária, «Prestação média da casa sobe para 455 €» (9/12/2026).", [
    "Prestação média do crédito à habitação: 455 €.",
    "É o valor de outubro, o mais alto da série do Banco de Portugal.",
    "Sobe há 14 meses seguidos.",
    "É uma média: a tua depende do capital, do prazo, do spread e do tipo de taxa."],
    ["créditohabitação", "prestação", "bancodeportugal", "imobiliário", "infoimobiliária"], False)

# ================= SEX 26/12 =================
D["20261226v1"] = V("Conta", "A CONTA DA SEMANA · CRÉDITO", "Fonte: Banco de Portugal, via Info Imobiliária (9/12/2026). Exemplo calculado por nós.", [
    [("h", "A prestação média desde 2018", 80), ("p", "Valores de outubro de 2026.", 46)],
    [("pair", ("EM DEZ. DE 2018", "267 €"), ("EM OUT. DE 2026", "455 €"))],
    [("num", "+188 €", 140), ("p", "por mês, mais 70,4% desde o início da série.", 44)],
    [("card", "NO ÚLTIMO ANO", "Mais 37 € por mês do que no final de 2025: 444 € ao longo de 12 meses.")],
    [("pn", "Os novos créditos tiveram taxa média de 3,12% em outubro.", 46)],
], ("Simula com os teus dados.", "Calculadora de crédito habitação"))
add("20261226v1", "09:30", "video", "Prestação média: de 267 € para 455 €",
    "Banco de Portugal, via Info Imobiliária, «Prestação média da casa sobe para 455 €» (9/12/2026). Exemplo calculado por nós.", [
    "A prestação média do crédito à habitação foi de 455 € em outubro.",
    "Quando a série começou, em dezembro de 2018, era de 267 €.",
    "Mais 188 € por mês, cerca de mais 70,4%.",
    "Face ao final de 2025, são mais 37 € por mês: 444 € ao longo de um ano.",
    "É uma média de todos os contratos, não a tua prestação."],
    ["créditohabitação", "prestação", "bancodeportugal", "juros", "infoimobiliária"], False,
    "Prestação média do crédito: de 267 € para 455 €")

D["20261226v2"] = V("Passo a passo", "PASSO A PASSO · CRÉDITO", "Fonte: Info Imobiliária, «Prestação da casa em atraso» (11/12/2026), com o Decreto-Lei n.º 227/2012.", [
    [("h", "Falhaste uma prestação? O PERSI passo a passo", 70)],
    [("card", "ATÉ 15 DIAS", "O banco avisa-te do atraso e tenta perceber o motivo.")],
    [("card", "DO 31.º AO 60.º DIA", "Integração obrigatória no PERSI, ou logo que a peças. Tens 10 dias para entregar os documentos.")],
    [("card", "ATÉ 30 DIAS DEPOIS", "O banco apresenta propostas. Tu respondes em 15 dias.")],
    [("pn", "Enquanto o PERSI dura, o banco não pode ir a tribunal contra ti.", 48)],
], ("Avisa o banco logo que prevejas falhar.", "Calculadora de crédito habitação"))
add("20261226v2", "14:15", "video", "PERSI: os prazos quando falhas uma prestação",
    "Info Imobiliária, «Prestação da casa em atraso: o que acontece e o que o banco pode cobrar» (11/12/2026), com o Decreto-Lei n.º 227/2012.", [
    "Falhaste uma prestação do crédito habitação? Há um procedimento: o PERSI.",
    "Até 15 dias após o vencimento, o banco avisa-te do atraso.",
    "Entre o 31.º e o 60.º dia, a integração no PERSI é obrigatória.",
    "Tens 10 dias para entregar os documentos. O banco propõe em até 30 dias e tu respondes em 15.",
    "Enquanto o PERSI dura, o banco não pode ir a tribunal contra ti."],
    ["PERSI", "créditohabitação", "prestaçãoematraso", "imobiliário", "infoimobiliária"], True,
    "Prestação em atraso: os prazos do PERSI passo a passo")

D["20261226v3"] = V("Erro comum", "ERRO COMUM · CASA E VIDA", "Fonte: Info Imobiliária, «Janelas eficientes» (15/12/2026), com a DECO PROteste.", [
    [("h", "Comparar janelas sem os números certos", 76)],
    [("card", "O ERRO", "Escolher só pelo preço ou por uma promessa de poupança sem números.")],
    [("card", "PEDE A ETIQUETA", "A CLASSE+ da ADENE vai de F a A+. Compara orçamentos em pé de igualdade.")],
    [("card", "SEM ETIQUETA", "Pede o Uw, de preferência abaixo de 2 W/m²K, e a permeabilidade ao ar de classe 3 ou 4.")],
    [("pn", "Uma boa janela mal instalada perde desempenho.", 50)],
], ("Pede números, não promessas.", "Mais dicas no site"))
add("20261226v3", "20:45", "video", "Erro comum: comprar janelas sem pedir os números",
    "Info Imobiliária, «Janelas eficientes: como escolher e quando compensa trocar as janelas de casa» (15/12/2026), com a DECO PROteste e a ADENE.", [
    "Erro comum: escolher janelas só pelo preço.",
    "Pede a etiqueta CLASSE+, que vai de F a A+.",
    "Sem etiqueta, pede o Uw, de preferência abaixo de 2 W/m²K.",
    "Pede também a permeabilidade ao ar, de preferência de classe 3 ou 4.",
    "Uma boa janela mal instalada perde desempenho."],
    ["janelas", "errocomum", "casaevida", "dicasdecasa", "infoimobiliária"], False,
    "Erro comum ao trocar janelas: não pedir estes números")

D["20261226c"] = C("Guia", "GUIA · IMPOSTOS", "IMI EM 2027", "Fonte: Info Imobiliária (11/11/2026) e ComparaJá (28/10/2026). Informação geral.", [
    [("h", "IMI de 2026, pago em 2027: afeta-te?", 74), ("p", "Pela atualização do VPT.", 46)],
    [("card", "QUEM É AFETADO", "Casas cuja última avaliação ou atualização do VPT foi em 2023. Vê a caderneta predial no Portal das Finanças.")],
    [("card", "QUANTO SOBE", "Na habitação, 3% sobre o VPT. No comércio, serviços e indústria, 4%.")],
    [("card", "AS PRESTAÇÕES", "Até 100 €: uma vez, em maio. De 100 a 500 €: duas, em maio e novembro. Acima de 500 €: três.")],
    END("Confirma o ano da avaliação."),
])
add("20261226c", "11:30", "carrossel", "IMI pago em 2027: quem sobe e como ver", "Info Imobiliária (11/11/2026) e ComparaJá (28/10/2026), que citam a Portaria n.º 457/2026/1. Prestações: Info Imobiliária, «Prazos de pagamento do IMI» (6/12/2026).", [
    "IMI pago em 2027: afeta-te?",
    "Sobem as casas cuja última avaliação ou atualização do VPT foi em 2023.",
    "Na habitação, a atualização é de 3% sobre o VPT.",
    "Vê o ano da avaliação na caderneta predial, no Portal das Finanças.",
    "Pagas em prestações: uma até 100 €, duas de 100 a 500 € e três acima de 500 €."],
    ["IMI", "VPT", "impostos", "imobiliário", "infoimobiliária"], False)

D["20261226i"] = I("Dado", "O DADO · VENDER", "Fonte: Info Imobiliária, «Vender casa arrendada» (17/12/2026), com o Código Civil.", [
    ("h", "Vendeste sem avisar o inquilino?", 80), ("num", "6 meses", 130),
    ("pn", "É o prazo para o inquilino propor a ação de preferência, desde que soube da venda.", 44), ("p", "O comprador pode perder a casa. Envia sempre a carta registada.", 38)])
add("20261226i", "16:15", "imagem", "Preferência do inquilino: 6 meses para propor a ação", "Info Imobiliária, «Vender casa arrendada: o inquilino tem direito de preferência?» (17/12/2026), com o Código Civil.", [
    "Vendeste casa arrendada sem avisar o inquilino?",
    "Ele tem seis meses para propor uma ação de preferência.",
    "O prazo conta do momento em que toma conhecimento da venda.",
    "O comprador pode perder a casa. Envia sempre a carta registada."],
    ["vendercasa", "arrendamento", "inquilino", "imobiliário", "infoimobiliária"])

# ================= SÁB 27/12 =================
D["20261227v1"] = V("Conta", "A CONTA DA SEMANA · CRÉDITO", "Fonte: Info Imobiliária (27/11/2026). Ainda falta publicação. Exemplo calculado por nós.", [
    [("h", "Amortizar sem comissão: quanto poupas?", 78), ("p", "O Parlamento aprovou propostas, mas falta a publicação.", 42)],
    [("card", "A COMISSÃO ATUAL", "Na taxa variável, até 0,5% do valor amortizado.")],
    [("pair", ("AMORTIZAR 10 000 €", "50 €"), ("AMORTIZAR 25 000 €", "125 €"))],
    [("pn", "Poupança possível se a comissão deixar de poder ser cobrada.", 48)],
    [("card", "ANTES DE AMORTIZAR", "Confirma no contrato e com o banco. Não amortizes à pressa.")],
], ("Confirma no teu contrato.", "Calculadora de crédito habitação"))
add("20261227v1", "10:15", "video", "Amortizar sem comissão: 50 € e 125 € de poupança possível",
    "Info Imobiliária, «OE2027 aprovado: o que o Orçamento já decidiu» (27/11/2026) e «Amortizar o crédito da casa sem comissão» (20/11/2026). Exemplo calculado por nós.", [
    "Amortizar o crédito sem comissão: o que se sabe.",
    "O Parlamento aprovou propostas sobre a comissão de reembolso antecipado, mas falta a publicação.",
    "Com uma comissão de 0,5%, amortizar 10 000 € custa 50 €.",
    "Amortizar 25 000 € custa 125 €.",
    "Se a comissão deixar de poder ser cobrada, esses valores ficam contigo."],
    ["créditohabitação", "amortização", "OE2027", "imobiliário", "infoimobiliária"], False,
    "Amortizar o crédito sem comissão: quanto poderias poupar")

D["20261227v2"] = V("Notícia", "O QUE MUDA · VENDER", "Fonte: Info Imobiliária (23/11/2026). Aprovado na especialidade. Exemplo calculado por nós.", [
    [("h", "Segundas casas: mais-valias até 300 mil €", 76), ("p", "Foi uma proposta do PS, aprovada na especialidade.", 42)],
    [("card", "A PROPOSTA", "Regime de três anos: isenção de IRS na venda até 300 000 €. Entre 300 000 € e 500 000 €, só 25% da mais-valia é tributada.")],
    [("card", "CASA A", "Comprada por 160 000 € e vendida por 280 000 €: mais-valia de 120 000 €, isenta.")],
    [("card", "CASA B", "Vendida por 400 000 €: mais-valia de 240 000 €. Entra no IRS 25%, ou seja, 60 000 €.")],
    [("pn", "Exige que o comprador passe a morar na casa, ou arrendamento acessível. Confirma a versão final.", 42)],
], ("Usa a calculadora de mais-valias.", "Calculadora de mais-valias"))
add("20261227v2", "13:30", "video", "Mais-valias em segundas casas: a proposta aprovada na especialidade",
    "Info Imobiliária, «Mais-valias em segundas casas: isenção até 300 mil euros aprovada na especialidade» (23/11/2026) e «OE2027 aprovado» (27/11/2026). Exemplo calculado por nós.", [
    "Mais-valias em segundas casas: o que foi aprovado na especialidade do OE2027.",
    "Regime de três anos: isenção de IRS na venda até 300 000 €.",
    "Entre 300 000 € e 500 000 €, só 25% da mais-valia seria tributada.",
    "Exemplo: casa comprada por 160 000 € e vendida por 280 000 €. Mais-valia de 120 000 €, isenta.",
    "Vendida por 400 000 €: a mais-valia é de 240 000 € e entram no IRS 60 000 €. Confirma a versão final."],
    ["maisvalias", "OE2027", "vendercasa", "IRS", "infoimobiliária"], True,
    "Mais-valias em segundas casas: o que foi aprovado e o que falta")

D["20261227v3"] = V("A ou B", "A OU B · ARRENDAR OU COMPRAR", "Fonte: idealista/news (9/12/2026), via Info Imobiliária (15/12/2026). T2, 3.º trimestre de 2026.", [
    [("h", "Comprar ou arrendar depende da cidade", 80)],
    [("card", "LISBOA", "Prestação de 1 957 € e renda de 1 917 €: comprar custa 2% mais. Poupanças de 101 887 €.")],
    [("card", "PORTO", "Prestação de 1 485 € e renda de 1 295 €: comprar custa 15% mais.")],
    [("card", "GUARDA", "A prestação fica 30% abaixo da renda. Em Castelo Branco, 28%.")],
    [("pn", "A média nacional esconde estas diferenças.", 52)],
], ("Faz a conta da tua zona.", "Calculadora arrendar ou comprar"))
add("20261227v3", "19:15", "video", "Comprar ou arrendar um T2: Lisboa, Porto e Guarda",
    "idealista/news (9/12/2026), via Info Imobiliária, «Comprar casa sai 16% mais barato do que arrendar» (15/12/2026).", [
    "Comprar ou arrendar um T2 depende da cidade.",
    "Lisboa: prestação de 1 957 € e renda de 1 917 €. Comprar custa 2% mais.",
    "Porto: prestação de 1 485 € e renda de 1 295 €. Comprar custa 15% mais.",
    "Guarda: a prestação fica 30% abaixo da renda. Em Castelo Branco, 28%.",
    "A média nacional esconde estas diferenças."],
    ["arrendarouacomprar", "idealista", "rendas", "comprarcasa", "infoimobiliária"], False,
    "Comprar ou arrendar um T2: Lisboa, Porto e Guarda")

D["20261227c"] = C("Guia", "GUIA · ARRENDAR", "DEDUÇÃO DAS RENDAS", "Fonte: Info Imobiliária, «Dedução das rendas no IRS» (20/12/2026). Informação geral.", [
    [("h", "Dedução das rendas no IRS: o essencial", 76), ("p", "Para inquilinos com habitação permanente.", 46)],
    [("card", "QUANTO", "15% das rendas pagas, até 700 € (rendas de 2025), 900 € (rendas de 2026) ou 1 000 € (a partir de 2027).")],
    [("card", "O QUE PRECISAS", "Contrato registado nas Finanças e rendas comunicadas pelo senhorio, em regra por recibos eletrónicos.")],
    [("card", "ATENÇÃO", "Não se acumula com a dedução dos juros de crédito contratado até 2011.")],
    END("Confirma no e-Fatura a partir de 15 de março."),
])
add("20261227c", "12:15", "carrossel", "Dedução das rendas no IRS: o essencial para inquilinos", "Info Imobiliária, «Dedução das rendas no IRS: quanto podes deduzir como inquilino» (20/12/2026), com o artigo 78.º-E do Código do IRS.", [
    "Dedução das rendas no IRS: o essencial.",
    "Deduzes 15% das rendas, até 700 € (rendas de 2025), 900 € (2026) ou 1 000 € (a partir de 2027).",
    "O contrato tem de estar registado e as rendas comunicadas pelo senhorio.",
    "Não se acumula com a dedução dos juros de crédito contratado até 2011.",
    "A partir de 15 de março, confirma as rendas no e-Fatura."],
    ["IRS", "arrendamento", "inquilino", "rendas", "infoimobiliária"], True)

D["20261227i"] = I("Dado", "O DADO · IMPOSTOS", "Fonte: Info Imobiliária (11/11/2026) e ComparaJá (28/10/2026). Exemplo com taxa municipal mantida.", [
    ("h", "IMI de 600 € em 2027", 84), ("pair", ("ANTES", "600 €"), ("DEPOIS", "618 €")),
    ("pn", "Com a atualização de 3% do VPT, se a tua casa foi avaliada em 2023.", 44), ("p", "A taxa municipal mantém-se. Vê o ano da avaliação na caderneta predial.", 38)])
add("20261227i", "15:45", "imagem", "IMI: 600 € passam a 618 € com o VPT atualizado", "Info Imobiliária, «IMI: casas avaliadas em 2023 podem ter o valor patrimonial atualizado em 3%» (11/11/2026), e ComparaJá (28/10/2026). Exemplo com a taxa municipal mantida.", [
    "IMI de 600 € hoje? Em 2027 pode ser 618 €.",
    "É o efeito da atualização de 3% do VPT nas casas avaliadas em 2023.",
    "A taxa municipal mantém-se.",
    "Vê o ano da avaliação na caderneta predial."],
    ["IMI", "VPT", "impostos", "imobiliário", "infoimobiliária"], False)

verifica(P)
