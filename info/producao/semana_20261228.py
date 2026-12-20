# Info Imobiliária - 28/12/2026 a 3/1/2027. Factos lidos nos artigos publicados do site (23/11 a 20/12/2026) e em imprensa (12 a 17/12/2026); contas verificadas abaixo.
from modelos import V, C, I, END
from plano_comum import novo_P, verifica
import datetime as dt

pm = lambda P, t, n=360: (lambda r: P * r / (1 - (1 + r) ** -n))(t / 12)
# terminar contrato
assert 750 * 3 == 2250 and 120 - 30 == 90
# garantia pública
assert 60000 + 180000 == 240000 and 240000 * .10 == 24000
# BdP
assert 188 / 287 > .65 and 114 / 187 > .6  # mais de metade dos municípios com informação
# mais-valias
assert 400000 - 160000 == 240000 and 240000 * .25 == 60000
# participação da doação: 15/1/2027 + fim do 3.º mês seguinte = 30/4/2027
assert dt.date(2027, 4, 30) == dt.date(2027, 5, 1) - dt.timedelta(1)
# dedução: renda a partir da qual se atinge cada teto
assert round(700 / .15 / 12) == 389 and round(900 / .15 / 12) == 500 and round(1000 / .15 / 12) == 556
# IMT habitação própria (atualização de 2,3%)
assert round(106346 * 1.023) == 108792
# comprar vs arrendar: poupanças 20% de 250 000 e juros do 1.º ano
assert 250000 * .2 == 50000 and 250000 * .9 == 225000
_p = pm(225000, .0303); assert round(_p) == 952 and round(_p * 12) == 11427
_s = 225000; _j = 0
for _ in range(12):
    _i = _s * .0303 / 12; _j += _i; _s -= _p - _i
assert round(_j) == 6753 and round(225000 - _s) == 4674
# prestação média
assert 87 + 13 == 100
# comissão por atraso: 4%, mínimo 12 €, máximo 150 €
assert min(max(650 * .04, 12), 150) == 26 and min(max(100 * .04, 12), 150) == 12 and min(max(5000 * .04, 12), 150) == 150
# janelas / doações
assert 1440 / 180000 == .008

D = {}
P, add = novo_P()

# ================= SEG 28/12 =================
D["20261228v1"] = V("Conta", "A CONTA DA SEMANA · ARRENDAR", "Fonte: Info Imobiliária (13/12/2026). Exemplo calculado por nós.", [
    [("h", "Saíres antes do aviso: quanto pagas?", 84), ("p", "Renda de 750 € por mês.", 46)],
    [("card", "O QUE A LEI EXIGE", "120 dias de aviso, por exemplo, para denunciar um contrato de um ano ou mais.")],
    [("card", "O QUE DESTE", "Só 30 dias. Faltam 90 dias, ou seja, 3 meses.")],
    [("num", "2 250 €", 140), ("p", "de rendas pelo período de aviso em falta: 3 × 750 €.", 44)],
    [("pn", "Não pagas se a saída resulta de desemprego involuntário, incapacidade permanente ou morte.", 42)],
], ("Avisa a tempo e por escrito.", "Calculadora arrendar ou comprar"))
add("20261228v1", "10:45", "video", "Aviso curto ao senhorio: 2 250 € de rendas em falta",
    "Info Imobiliária, «Como terminar o contrato de arrendamento como inquilino: prazos e aviso» (13/12/2026), com os artigos 1098.º e 1100.º do Código Civil. Exemplo calculado por nós.", [
    "Avisaste o senhorio com menos tempo do que a lei exige?",
    "O contrato termina na mesma, mas pagas as rendas do período de aviso em falta.",
    "Exemplo: renda de 750 €, 120 dias exigidos e só 30 dados.",
    "Faltam 90 dias, 3 meses: 2 250 €.",
    "Não pagas se a saída resulta de desemprego involuntário, incapacidade permanente ou morte."],
    ["arrendamento", "inquilino", "contratodearrendamento", "imobiliário", "infoimobiliária"], True,
    "Avisar o senhorio fora de prazo: quanto pagas de rendas")

D["20261228v2"] = V("Notícia", "O QUE MUDA · COMPRAR", "Fonte: Info Imobiliária (23/11/2026). Aprovado na especialidade do OE2027. Exemplo calculado por nós.", [
    [("h", "Garantia pública também para quem constrói", 76), ("p", "Jovens até 35 anos.", 46)],
    [("card", "A PROPOSTA APROVADA", "Alarga a garantia à autoconstrução da primeira casa, incluindo construção modular ou pré-fabricada.")],
    [("card", "QUANTO", "Até 100% do terreno e da empreitada, com três anos de carência sem pagar capital nem juros.")],
    [("card", "EXEMPLO", "Terreno de 60 000 € e empreitada de 180 000 €: custo total de 240 000 €.")],
    [("pn", "Ainda não é lei. O decreto do OE2027 seguiu para Belém a 15 de dezembro.", 44)],
], ("Não assines a contar com isto.", "Calculadora de crédito habitação"))
add("20261228v2", "14:45", "video", "Garantia pública para jovens também para construir a primeira casa",
    "Info Imobiliária, «Garantia pública para jovens alargada à construção da primeira casa» (23/11/2026). Decreto do OE2027 enviado para Belém a 15/12/2026, segundo a Forbes Portugal. Exemplo calculado por nós.", [
    "Garantia pública para jovens também para quem constrói a primeira casa.",
    "Foi aprovada na especialidade do OE2027, para jovens até aos 35 anos.",
    "Abrange até 100% do terreno e da empreitada, com três anos de carência.",
    "Exemplo: terreno de 60 000 € e empreitada de 180 000 € somam 240 000 €.",
    "Ainda não é lei: o decreto do OE2027 seguiu para Belém a 15 de dezembro."],
    ["garantiapública", "jovens", "OE2027", "comprarcasa", "infoimobiliária"], False,
    "Garantia pública para jovens também para construir a primeira casa")

D["20261228v3"] = V("Erro comum", "ERRO COMUM · CRÉDITO", "Fonte: Info Imobiliária, «Prestação da casa em atraso» (11/12/2026), com o Banco de Portugal.", [
    [("h", "Esperar para falar com o banco", 90)],
    [("card", "O ERRO", "Deixar a situação arrastar-se na esperança de que se resolva sozinha.")],
    [("card", "O RISCO", "O incumprimento é comunicado à Central de Responsabilidades de Crédito e dificulta pedir crédito no futuro.")],
    [("card", "O QUE FAZER", "Avisa o banco assim que prevejas falhar. Podes pedir a integração no PERSI.")],
    [("pn", "Enquanto o PERSI dura, o banco não pode ir a tribunal contra ti.", 48)],
], ("Fala com o banco primeiro.", "Calculadora de crédito habitação"))
add("20261228v3", "20:00", "video", "Erro comum: esperar para falar com o banco",
    "Info Imobiliária, «Prestação da casa em atraso: o que acontece e o que o banco pode cobrar» (11/12/2026), com o Banco de Portugal.", [
    "Erro comum: deixar a prestação em atraso arrastar-se.",
    "O incumprimento é comunicado à Central de Responsabilidades de Crédito.",
    "Isso dificulta pedir crédito no futuro.",
    "Avisa o banco assim que prevejas falhar. Podes pedir a integração no PERSI.",
    "Enquanto o PERSI dura, o banco não pode ir a tribunal contra ti."],
    ["PERSI", "créditohabitação", "errocomum", "imobiliário", "infoimobiliária"], True,
    "Erro comum: esperar para falar com o banco quando falhas a prestação")

D["20261228c"] = C("Dado", "O DADO · MERCADO", "4 NÚMEROS DO BANCO DE PORTUGAL", "Fonte: Banco de Portugal, via Info Imobiliária (7/12/2026). Valores medianos por m².", [
    [("h", "Casas e rendas desde 2017", 82), ("p", "Até ao 2.º trimestre de 2026.", 46)],
    [("pair", ("CASAS", "+140%"), ("RENDAS", "+114%"))],
    [("card", "MAIS DO QUE DUPLICARAM", "Venda: 188 de 287 municípios. Rendas de novos contratos: 114 de 187.")],
    [("card", "ACIMA DE 200%", "Na venda, 25 municípios, incluindo Sintra, Seixal, Barreiro, Moita e Setúbal. Nas rendas, Grândola e Sines.")],
    END("Compara a tua zona."),
])
add("20261228c", "11:00", "carrossel", "Banco de Portugal: casas +140% e rendas +114% desde 2017", "Banco de Portugal, via Jornal Económico (20/11/2026) e Info Imobiliária (7/12/2026).", [
    "Casas e rendas desde 2017, segundo o Banco de Portugal.",
    "Valor mediano por m² até ao 2.º trimestre de 2026: casas +140% e rendas +114%.",
    "Os preços de venda mais do que duplicaram em 188 de 287 municípios.",
    "Nas rendas de novos contratos, aconteceu em 114 de 187.",
    "As maiores subidas estão nas áreas metropolitanas do Porto e de Lisboa e na Península de Setúbal."],
    ["bancodeportugal", "preçodascasas", "rendas", "mercadoimobiliário", "infoimobiliária"], False)

D["20261228i"] = I("Dado", "O DADO · ARRENDAR", "Fonte: Info Imobiliária (13/12/2026), com o Código Civil, artigos 1098.º e 1100.º.", [
    ("h", "Terminar o contrato de arrendamento", 76), ("num", "120 dias", 130),
    ("pn", "É o aviso de quem denuncia um contrato de um ano ou mais, depois de passar um terço do prazo.", 42), ("p", "Carta registada com aviso de receção. O e-mail sozinho não substitui a carta.", 38)])
add("20261228i", "16:30", "imagem", "Denúncia do contrato de arrendamento: 120 dias de aviso", "Info Imobiliária, «Como terminar o contrato de arrendamento como inquilino: prazos e aviso» (13/12/2026), com os artigos 1098.º e 1100.º do Código Civil.", [
    "Queres sair da casa arrendada antes do fim do contrato?",
    "Num contrato de um ano ou mais, o aviso é de 120 dias, depois de passar um terço do prazo.",
    "Envia carta registada com aviso de receção.",
    "O e-mail sozinho não substitui a carta."],
    ["arrendamento", "inquilino", "contratodearrendamento", "imobiliário", "infoimobiliária"])

# ================= TER 29/12 =================
D["20261229v1"] = V("Erro comum", "ERRO COMUM · CRÉDITO", "Fonte: Info Imobiliária, «Como ler a FINE» (19/12/2026).", [
    [("h", "Comparar propostas de crédito sem os mesmos dados", 70)],
    [("card", "O ERRO", "Pedir 150 000 € a 30 anos a um banco e 140 000 € a 35 anos a outro.")],
    [("card", "O RISCO", "Sem montante, prazo e tipo de taxa iguais, os números não se comparam.")],
    [("card", "FAZ ASSIM", "Pede a FINE a pelo menos três bancos. Compara o montante total a reembolsar e a TAEG.")],
    [("pn", "Soma o custo dos produtos associados ao desconto no spread.", 50)],
], ("Mesmos dados, em todos os bancos.", "Calculadora de crédito habitação"))
add("20261229v1", "09:00", "video", "Erro comum: comparar propostas com dados diferentes",
    "Info Imobiliária, «Como ler a FINE do crédito habitação e comparar propostas» (19/12/2026), com o Banco de Portugal.", [
    "Erro comum: comparar propostas de crédito com dados diferentes.",
    "Pede a FINE com o mesmo montante, o mesmo prazo e o mesmo tipo de taxa.",
    "Compara o montante total a reembolsar e a TAEG.",
    "Soma o custo dos produtos associados ao desconto no spread.",
    "Usa os 30 dias da proposta para comparar com calma."],
    ["créditohabitação", "FINE", "TAEG", "errocomum", "infoimobiliária"], False,
    "Erro comum: comparar propostas de crédito com dados diferentes")

D["20261229v2"] = V("Pergunta", "PERGUNTA DA SEMANA · VENDER", "Fonte: Info Imobiliária, «Como terminar o contrato com a imobiliária» (9/12/2026), com a Portaria n.º 228/2018.", [
    [("h", "Como sair do contrato com a imobiliária?", 76)],
    [("card", "O MODELO OFICIAL", "Renova-se por períodos iguais, salvo denúncia por carta registada com aviso de receção, pelo menos 10 dias antes do fim.")],
    [("card", "A TUA IMOBILIÁRIA", "Pode usar outro modelo. Vale o que está no teu contrato.")],
    [("card", "ATENÇÃO", "Se a comissão já era devida, a denúncia só vale para o futuro e não a apaga.")],
    [("pn", "Avisa cedo e por escrito, não só ao telefone.", 50)],
], ("Lê a cláusula da duração.", "Como vender casa, passo a passo"))
add("20261229v2", "13:00", "video", "Terminar o contrato com a imobiliária: o aviso de 10 dias",
    "Info Imobiliária, «Como terminar o contrato com a imobiliária: prazo, aviso e comissão» (9/12/2026), com a Portaria n.º 228/2018 e a Lei n.º 15/2013.", [
    "Queres sair do contrato com a imobiliária?",
    "No modelo oficial, o contrato renova-se, salvo denúncia por carta registada com aviso de receção.",
    "O aviso é de, pelo menos, 10 dias antes do fim.",
    "A tua imobiliária pode usar outro modelo. Vale o que está no contrato.",
    "Se a comissão já era devida, a denúncia só vale para o futuro."],
    ["mediaçãoimobiliária", "vendercasa", "comissão", "imobiliário", "infoimobiliária"], True,
    "Terminar o contrato com a imobiliária: prazo e aviso")

D["20261229v3"] = V("Pergunta", "PERGUNTA DA SEMANA · VENDER", "Fonte: Info Imobiliária, «Vender casa arrendada» (17/12/2026). Informação geral.", [
    [("h", "Vendeste a casa arrendada: o que acontece ao contrato?", 66)],
    [("card", "O CONTRATO", "Mantém-se até ao fim, com os mesmos direitos e deveres. O comprador passa a ser o novo senhorio.")],
    [("card", "O AVISO AO INQUILINO", "Por escrito, com a identificação do novo senhorio, a morada para contactos e a forma de pagar a renda.")],
    [("card", "AS VISITAS", "A lei não obriga o inquilino a deixar entrar compradores. Combina datas e horas com ele.")],
], ("Fala cedo com o inquilino.", "Como vender casa, passo a passo"))
add("20261229v3", "19:00", "video", "Vender casa arrendada: o que acontece ao contrato",
    "Info Imobiliária, «Vender casa arrendada: o inquilino tem direito de preferência?» (17/12/2026).", [
    "Vendeste a casa arrendada? O contrato não acaba.",
    "Mantém-se até ao fim, com os mesmos direitos e deveres.",
    "O comprador passa a ser o novo senhorio.",
    "O inquilino deve receber um aviso escrito com o novo senhorio, a morada e a forma de pagar a renda.",
    "A lei não obriga o inquilino a deixar entrar compradores. Combina as visitas com ele."],
    ["vendercasa", "arrendamento", "inquilino", "senhorio", "infoimobiliária"], True,
    "Vender casa arrendada: o que acontece ao contrato de arrendamento")

D["20261229c"] = C("Dado", "O DADO · CRÉDITO", "4 NÚMEROS DA PRESTAÇÃO", "Fonte: Banco de Portugal, via Info Imobiliária (9/12/2026). Dados de outubro de 2026.", [
    [("h", "A prestação média e as taxas em outubro", 74), ("p", "Dados do Banco de Portugal.", 46)],
    [("pair", ("PRESTAÇÃO MÉDIA", "455 €"), ("NOVOS CRÉDITOS", "3,12%"))],
    [("card", "A SÉRIE", "14 meses seguidos a subir. Mais 5 € do que em setembro e mais 9,6% do que há um ano.")],
    [("card", "TAXA MISTA", "É 87% dos novos empréstimos, com taxa média de 2,98%. A variável ficou nos 3,46%.")],
    END("Simula a tua prestação."),
])
add("20261229c", "12:45", "carrossel", "Crédito à habitação: 4 números de outubro", "Banco de Portugal, via Info Imobiliária, «Prestação média da casa sobe para 455 €» (9/12/2026), com a ComparaJá.", [
    "Crédito à habitação em outubro: 4 números.",
    "Prestação média: 455 €, o valor mais alto da série e o 14.º mês seguido a subir.",
    "Novos empréstimos: taxa média de 3,12%, contra 3,08% em setembro.",
    "A taxa mista pesa 87% dos novos empréstimos, com 2,98%. A variável ficou nos 3,46%.",
    "São médias: a tua prestação depende do capital, do prazo, do spread e do tipo de taxa."],
    ["créditohabitação", "prestação", "bancodeportugal", "juros", "infoimobiliária"], False)

D["20261229i"] = I("Dado", "O DADO · IMPOSTOS", "Fonte: Info Imobiliária, «Imposto do Selo em heranças e doações de casa» (16/12/2026).", [
    ("h", "Doaste uma casa? Quando declarar", 80), ("pair", ("DOAÇÃO A", "15 jan. 2027"), ("PRAZO ATÉ", "30 abr. 2027")),
    ("pn", "A participação faz-se até ao fim do terceiro mês seguinte à doação.", 44), ("p", "Entrega-se o Modelo 1 no Portal das Finanças.", 38)])
add("20261229i", "17:00", "imagem", "Doação de casa: prazo para participar às Finanças", "Info Imobiliária, «Imposto do Selo em heranças e doações de casa: quem paga e quem está isento» (16/12/2026). Exemplo de prazo calculado por nós.", [
    "Vais doar uma casa? Tens de a participar às Finanças.",
    "O prazo termina no fim do terceiro mês seguinte à doação.",
    "Doação a 15 de janeiro de 2027: prazo até 30 de abril de 2027.",
    "Entrega o Modelo 1 no Portal das Finanças."],
    ["doação", "impostodoselo", "Finanças", "imobiliário", "infoimobiliária"])

# ================= QUA 30/12 =================
D["20261230v1"] = V("Conta", "A CONTA DA SEMANA · VENDER", "Fonte: Info Imobiliária (23/11/2026). Proposta aprovada na especialidade. Exemplo calculado por nós.", [
    [("h", "Venda de segunda casa por 400 000 €", 82), ("p", "A proposta para o intervalo de 300 a 500 mil €.", 44)],
    [("card", "O EXEMPLO", "Casa comprada por 160 000 € e vendida por 400 000 €: mais-valia de 240 000 €.")],
    [("card", "O QUE ENTRA NO IRS", "Só 25% da mais-valia: 60 000 €. A taxa depende do teu rendimento.")],
    [("card", "AS CONDIÇÕES", "A casa passar a habitação própria e permanente do comprador, ou arrendamento acessível.")],
    [("pn", "Ainda é uma proposta. Aplicam-se as regras atuais até ser lei.", 48)],
], ("Simula as regras de hoje.", "Calculadora de mais-valias"))
add("20261230v1", "10:20", "video", "Segunda casa vendida por 400 000 €: a proposta de mais-valias",
    "Info Imobiliária, «Mais-valias em segundas casas: isenção até 300 mil euros aprovada na especialidade» (23/11/2026). Exemplo calculado por nós.", [
    "Vendeste uma segunda casa por 400 000 €? A proposta aprovada na especialidade.",
    "Entre 300 000 € e 500 000 €, só 25% da mais-valia seria tributada.",
    "Exemplo: casa comprada por 160 000 € e vendida por 400 000 €. Mais-valia de 240 000 €.",
    "Entrariam no IRS 60 000 €. A taxa depende do teu rendimento.",
    "Ainda é uma proposta. Até ser lei, aplicam-se as regras atuais."],
    ["maisvalias", "OE2027", "vendercasa", "IRS", "infoimobiliária"], True,
    "Segunda casa vendida por 400 000 €: o que propõe o regime de mais-valias")

D["20261230v2"] = V("Notícia", "NOTÍCIA · MERCADO", "Fonte: idealista, via Info Imobiliária (7/12/2026). Preços pedidos, não de escritura.", [
    [("h", "Preço pedido: onde subiu mais num ano", 80), ("p", "Novembro de 2026, face a novembro de 2025.", 44)],
    [("card", "AS MAIORES SUBIDAS", "Vila Real, 21,5%. Beja, 16,9%. Leiria, 14,8%.")],
    [("card", "AS MENORES", "Lisboa, 2,4%. Porto, 5,3%. Continuam entre as mais caras.")],
    [("card", "POR REGIÕES", "Alentejo, +13,9%. Açores, +11,6%. Centro, +11,4%. Norte e Madeira, 3,4%.")],
    [("pn", "A média nacional foi de 6,8%.", 52)],
], ("Compara a tua zona.", "Calculadora de custos de aquisição"))
add("20261230v2", "14:10", "video", "Preço pedido das casas: onde subiu mais num ano",
    "idealista, via Info Imobiliária, «Preço pedido das casas sobe para 3.273 €/m² em novembro» (7/12/2026).", [
    "Preço pedido das casas em novembro: onde subiu mais num ano?",
    "Vila Real, 21,5%. Beja, 16,9%. Leiria, 14,8%.",
    "Lisboa subiu 2,4% e o Porto 5,3%, mas continuam entre as cidades mais caras.",
    "Por regiões: Alentejo, 13,9%. Açores, 11,6%. Centro, 11,4%.",
    "São preços de anúncio, não de escritura."],
    ["preçodascasas", "idealista", "mercadoimobiliário", "comprarcasa", "infoimobiliária"], False,
    "Preço pedido das casas: onde subiu mais num ano")

D["20261230v3"] = V("Checklist", "CHECKLIST · COMPRAR", "Fonte: Info Imobiliária, «Comprar casa em planta» (12/12/2026), com a DECO PROteste.", [
    [("h", "Casa em planta: os 5 riscos", 84)],
    [("chk", "Não há casa para visitar"), ("chk", "Os documentos do construtor podem ser escassos"), ("chk", "O empreendimento pode ficar diferente do projetado")],
    [("chk", "A casa pode não ficar pronta na data prevista"), ("chk", "O promotor pode entrar em insolvência"), ("card", "COMO TE PROTEGES", "Com cláusulas escritas no contrato-promessa.")],
], ("Lê tudo antes de pagar o sinal.", "Como comprar casa, passo a passo"))
add("20261230v3", "20:20", "video", "Casa em planta: os 5 riscos apontados pela DECO PROteste",
    "Info Imobiliária, «Comprar casa em planta: o que exigir no contrato antes de pagar o sinal» (12/12/2026), com a DECO PROteste.", [
    "Casa em planta: 5 riscos a conhecer antes de pagar.",
    "Não há casa para visitar, só plantas.",
    "A informação do construtor pode ser escassa e o empreendimento pode ficar diferente.",
    "A casa pode não estar pronta na data prevista e o promotor pode entrar em insolvência.",
    "A tua proteção tem de ficar escrita no contrato-promessa."],
    ["casaemplanta", "CPCV", "comprarcasa", "DECO", "infoimobiliária"], True,
    "Casa em planta: os 5 riscos que a DECO PROteste aponta")

D["20261230c"] = C("Guia", "GUIA · IMPOSTOS", "IMT JOVEM", "Fonte: Info Imobiliária, «IMT Jovem» (15/12/2026), com idealista/news (9/12/2026). Informação geral.", [
    [("h", "IMT Jovem: o que tens de cumprir", 80), ("p", "A isenção para a primeira casa.", 46)],
    [("card", "AS CONDIÇÕES", "Compra até aos 35 anos e imóvel destinado exclusivamente a habitação.")],
    [("card", "OS SEIS ANOS", "A isenção caduca se, nos seis anos seguintes, a casa tiver outro destino. Pagas então o imposto.")],
    [("card", "A EXCEÇÃO DOS 100 KM", "Se mudares de trabalho para um local a mais de 100 km, não perdes a isenção, mesmo com outro empregador.")],
    END("Simula o imposto da tua casa."),
])
add("20261230c", "11:40", "carrossel", "IMT Jovem: as condições e a exceção dos 100 km", "Info Imobiliária, «IMT Jovem: mudar de emprego para mais de 100 km não te faz perder a isenção» (15/12/2026), com idealista/news (9/12/2026).", [
    "IMT Jovem: o que tens de cumprir.",
    "Compra até aos 35 anos e imóvel destinado exclusivamente a habitação.",
    "Se, nos seis anos seguintes, a casa tiver outro destino, a isenção caduca.",
    "Mudar de trabalho para um local a mais de 100 km não te faz perder a isenção, mesmo com outro empregador.",
    "Guarda o novo contrato e a prova da distância."],
    ["IMTjovem", "IMT", "comprarcasa", "jovens", "infoimobiliária"])

D["20261230i"] = I("Dado", "O DADO · IMPOSTOS", "Fonte: Info Imobiliária, «Imposto do Selo em heranças e doações de casa» (16/12/2026).", [
    ("h", "Doações sem Imposto do Selo", 84), ("pair", ("ATÉ", "500 €"), ("ENTRE FAMILIARES", "5 000 €")),
    ("pn", "Doações de bens ou valores até 500 €. Donativos até 5 000 € entre cônjuge, descendentes e ascendentes.", 40), ("p", "Para uma casa, estes limites não ajudam.", 38)])
add("20261230i", "16:20", "imagem", "Selo: doações isentas até 500 € e 5 000 €", "Info Imobiliária, «Imposto do Selo em heranças e doações de casa: quem paga e quem está isento» (16/12/2026).", [
    "Há transmissões que nem chegam a ser sujeitas a Imposto do Selo.",
    "Doações de bens ou valores até 500 €.",
    "Donativos até 5 000 € entre cônjuge ou unido de facto, descendentes e ascendentes.",
    "Para uma casa, estes limites não ajudam."],
    ["impostodoselo", "doação", "herança", "imobiliário", "infoimobiliária"])

# ================= QUI 31/12 =================
D["20261231v1"] = V("Conta", "A CONTA DA SEMANA · ARRENDAR", "Fonte: Info Imobiliária, «Dedução das rendas no IRS» (20/12/2026). Exemplo calculado por nós.", [
    [("h", "Que renda atinge o teto da dedução?", 80), ("p", "15% das rendas pagas por ano.", 46)],
    [("card", "TETO DE 700 €", "A partir de cerca de 389 € de renda por mês.")],
    [("card", "TETO DE 900 €", "A partir de 500 € por mês. É o limite das rendas de 2026.")],
    [("card", "TETO DE 1 000 €", "A partir de cerca de 556 € por mês. É o limite a partir das rendas de 2027.")],
    [("pn", "Acima desse valor, mais renda já não aumenta a dedução.", 50)],
], ("Confirma o registo do contrato.", "Calculadora arrendar ou comprar"))
add("20261231v1", "09:50", "video", "Dedução das rendas: a partir de que renda atinges o teto",
    "Info Imobiliária, «Dedução das rendas no IRS: quanto podes deduzir como inquilino» (20/12/2026). Exemplo calculado por nós.", [
    "Deduzes 15% das rendas ao IRS, até um teto anual.",
    "Para atingires o teto de 700 €, basta uma renda de cerca de 389 € por mês.",
    "O teto de 900 € (rendas de 2026) atinge-se a partir de 500 € por mês.",
    "O de 1 000 € (a partir das rendas de 2027) atinge-se com cerca de 556 € por mês.",
    "Acima disso, mais renda já não aumenta a dedução."],
    ["IRS", "arrendamento", "inquilino", "rendas", "infoimobiliária"], True,
    "Dedução das rendas no IRS: a partir de que renda atinges o teto")

D["20261231v2"] = V("Notícia", "O QUE MUDA · CONSTRUIR", "Fonte: ECO, 12/5/2026, e Executive Digest. Informação geral. Confirma as condições.", [
    [("h", "IVA da construção a 6%", 90), ("p", "Pacote fiscal da habitação, promulgado em maio de 2026.", 42)],
    [("card", "ONDE SE APLICA", "Empreitadas de habitação própria permanente com preço de venda até 660 982 €, ou habitação para arrendamento com renda até 2 300 € por mês.")],
    [("card", "ATÉ QUANDO", "Obras com início de procedimento entre 25 de setembro de 2025 e 31 de dezembro de 2029.")],
    [("card", "QUEM CONSTRÓI PARA SI", "Pode pedir a restituição parcial do IVA à AT, em 12 meses após a licença de utilização.")],
], ("Confirma as condições.", "Calculadora de custos de aquisição"))
add("20261231v2", "13:20", "video", "IVA da construção a 6%: onde se aplica",
    "ECO, «O pacote fiscal da habitação explicado em 13 pontos» (12/5/2026), e Executive Digest (12/5/2026).", [
    "IVA da construção a 6%, em vez de 23%.",
    "Aplica-se a empreitadas de habitação própria permanente com preço de venda até 660 982 €.",
    "Ou a habitação para arrendamento com renda até 2 300 € por mês.",
    "Para obras com início de procedimento entre 25 de setembro de 2025 e 31 de dezembro de 2029.",
    "Quem constrói para si pode pedir a restituição parcial do IVA à AT."],
    ["IVA", "construção", "habitação", "imobiliário", "infoimobiliária"], True,
    "IVA da construção a 6%: onde se aplica e até quando")

D["20261231v3"] = V("Pergunta", "PERGUNTA DA SEMANA · IMPOSTOS", "Fonte: Info Imobiliária, «Imposto do Selo em heranças e doações» (16/12/2026). Informação geral.", [
    [("h", "Herança por partilhar: quem paga o IMI?", 76)],
    [("card", "O IMI", "Enquanto a partilha não é feita, é responsabilidade do cabeça de casal.")],
    [("card", "O AIMI", "Pode haver AIMI se a soma dos valores patrimoniais ultrapassar 600 000 €.")],
    [("card", "A PARTICIPAÇÃO", "É obrigatória sempre que o falecido tinha bens em Portugal, mesmo que todos os herdeiros estejam isentos.")],
], ("Trata do NIF da herança cedo.", "Mais dicas no site"))
add("20261231v3", "18:30", "video", "Herança por partilhar: quem paga o IMI e o AIMI",
    "Info Imobiliária, «Imposto do Selo em heranças e doações de casa: quem paga e quem está isento» (16/12/2026).", [
    "Herança por partilhar: quem paga o IMI?",
    "Enquanto a partilha não é feita, o IMI é responsabilidade do cabeça de casal.",
    "Pode haver AIMI se a soma dos valores patrimoniais ultrapassar 600 000 €.",
    "A participação do óbito é obrigatória, mesmo que todos os herdeiros estejam isentos.",
    "Pede o NIF de herança indivisa no Portal das Finanças."],
    ["herança", "IMI", "AIMI", "imobiliário", "infoimobiliária"], True,
    "Herança por partilhar: quem paga o IMI e o AIMI")

D["20261231c"] = C("Checklist", "CHECKLIST · CASA E VIDA", "ANTES DE 1 DE JANEIRO", "Fonte: Info Imobiliária (9/12 e 20/12/2026), com a Doutor Finanças. Informação geral.", [
    [("h", "3 confirmações antes do ano acabar", 78), ("p", "Para inquilinos, senhorios e proprietários.", 46)],
    [("card", "INQUILINO", "Confirma no Portal das Finanças que o contrato está registado e que o senhorio emitiu os recibos de todas as rendas.")],
    [("card", "SENHORIO", "Se vais arrendar, confirma com um contabilista se a data de início do contrato conta para a taxa de 10% de IRS.")],
    [("card", "PROPRIETÁRIO", "Vê na caderneta predial o ano de avaliação do VPT. A nova avaliação é gratuita e pode pedir-se de três em três anos.")],
    END("Guarda os comprovativos."),
])
add("20261231c", "12:10", "carrossel", "Antes de 1 de janeiro: 3 confirmações para inquilinos, senhorios e proprietários", "Info Imobiliária, «Dedução das rendas no IRS» (20/12/2026) e «IRS das rendas a 10%» (9/12/2026), com a Doutor Finanças (19/10/2026).", [
    "Antes do ano acabar, confirma estas três coisas.",
    "Inquilino: o contrato está registado e o senhorio emitiu os recibos de todas as rendas?",
    "Senhorio: confirma com um contabilista se a data de início do contrato conta para a taxa de 10% de IRS.",
    "Proprietário: vê na caderneta predial o ano de avaliação do VPT.",
    "A nova avaliação é gratuita e pode pedir-se de três em três anos."],
    ["IRS", "IMI", "arrendamento", "imobiliário", "infoimobiliária"], True)

D["20261231i"] = I("Dado", "O DADO · CRÉDITO", "Fonte: Forbes Portugal, 17/12/2026, com a DECO PROteste.", [
    ("h", "Crédito revisto em janeiro?", 84), ("num", "+45%", 140),
    ("pn", "Foi o agravamento da média da Euribor a 6 meses ao longo de 2026, segundo a DECO PROteste.", 44), ("p", "Os créditos revistos em janeiro devem sentir aumento.", 38)])
add("20261231i", "15:20", "imagem", "Euribor a 6 meses: +45% em 2026", "Forbes Portugal (17/12/2026), com a DECO PROteste.", [
    "A tua prestação é revista em janeiro?",
    "A média da Euribor a 6 meses subiu 45% ao longo de 2026, segundo a DECO PROteste.",
    "Os créditos revistos em janeiro devem sentir aumento.",
    "Vê a data de revisão no teu contrato."],
    ["euribor", "BCE", "créditohabitação", "prestação", "infoimobiliária"], False)

# ================= SEX 1/1/2027 =================
D["20270101v1"] = V("Dado", "O DADO · CRÉDITO", "Fonte: Banco de Portugal, via Info Imobiliária (9/12/2026). Dados de outubro de 2026.", [
    [("h", "Taxa mista: a mais escolhida", 88), ("p", "Novos créditos à habitação em outubro.", 46)],
    [("num", "87%", 160), ("p", "dos novos empréstimos têm taxa mista.", 46)],
    [("pair", ("TAXA MISTA", "2,98%"), ("TAXA VARIÁVEL", "3,46%"))],
    [("pn", "A taxa média dos novos empréstimos foi de 3,12%.", 50)],
    [("card", "ATENÇÃO", "São médias. A tua taxa depende do banco, do spread e do prazo da parte fixa.")],
], ("Compara fixa, variável e mista.", "Calculadora de crédito habitação"))
add("20270101v1", "11:30", "video", "Taxa mista: 87% dos novos créditos à habitação",
    "Banco de Portugal, via Info Imobiliária, «Prestação média da casa sobe para 455 €» (9/12/2026), com a ComparaJá.", [
    "Taxa mista: a mais escolhida nos novos créditos à habitação.",
    "Em outubro, pesou 87% dos novos empréstimos.",
    "A taxa mista média foi de 2,98% e a variável de 3,46%.",
    "A taxa média de todos os novos empréstimos foi de 3,12%.",
    "São médias: a tua taxa depende do banco, do spread e do prazo."],
    ["créditohabitação", "taxamista", "juros", "bancodeportugal", "infoimobiliária"], False,
    "Taxa mista: 87% dos novos créditos à habitação")

D["20270101v2"] = V("Conta", "A CONTA DA SEMANA · COMPRAR", "Fonte: idealista/news (9/12/2026), via Info Imobiliária. Exemplo calculado por nós.", [
    [("h", "Quanto deves ter de lado para comprar?", 80), ("p", "Casa de 250 000 €.", 46)],
    [("card", "A ENTRADA", "Com financiamento de 90%, a entrada é de 10%: 25 000 €.")],
    [("card", "AS DESPESAS", "Impostos e despesas de compra podem rondar outros 10%: 25 000 €.")],
    [("num", "50 000 €", 140), ("p", "de poupanças, 20% do preço.", 44)],
    [("pn", "Na média nacional de um T2, o idealista estima 62 717 €.", 46)],
], ("Faz as contas da tua casa.", "Calculadora de custos de aquisição"))
add("20270101v2", "15:15", "video", "Quanto ter de lado para comprar: 20% do preço",
    "idealista/news (9/12/2026), via Info Imobiliária, «Comprar casa sai 16% mais barato do que arrendar» (15/12/2026). Exemplo calculado por nós.", [
    "Quanto deves ter de lado para comprar casa?",
    "Casa de 250 000 € com financiamento de 90%: entrada de 25 000 €.",
    "Mais cerca de 10% para impostos e despesas: 25 000 €.",
    "Ao todo, 50 000 €, ou seja, 20% do preço.",
    "Na média nacional de um T2, o idealista estima 62 717 €."],
    ["comprarcasa", "entrada", "poupanças", "mercadoimobiliário", "infoimobiliária"], False,
    "Quanto ter de lado para comprar casa: a conta dos 20%")

D["20270101v3"] = V("Pergunta", "PERGUNTA DA SEMANA · VENDER", "Fonte: Info Imobiliária, «Como terminar o contrato com a imobiliária» (9/12/2026), com a Lei n.º 15/2013.", [
    [("h", "Exclusividade: quando é devida a comissão?", 74)],
    [("card", "COM EXCLUSIVIDADE", "Se o negócio falha por causa imputável a ti, a comissão acordada também é devida.")],
    [("card", "COM CPCV", "Se o contrato previa a comissão nessa fase, é devida logo que o CPCV é celebrado.")],
    [("card", "SEM NEGÓCIO", "Em regra, sem negócio concluído não há comissão. Estas são as exceções.")],
    [("pn", "Lê a cláusula da exclusividade antes de assinar.", 50)],
], ("Lê o contrato de mediação.", "Como vender casa, passo a passo"))
add("20270101v3", "20:10", "video", "Mediação com exclusividade: quando é devida a comissão",
    "Info Imobiliária, «Como terminar o contrato com a imobiliária: prazo, aviso e comissão» (9/12/2026), com os artigos 16.º e 19.º da Lei n.º 15/2013.", [
    "Contrato de mediação: quando é devida a comissão?",
    "Em regra, sem negócio concluído não há comissão.",
    "Com exclusividade, se o negócio falha por causa imputável a ti, a comissão acordada também é devida.",
    "Se o contrato previa a comissão no CPCV, é devida logo que o CPCV é celebrado.",
    "Lê a cláusula da exclusividade antes de assinar."],
    ["mediaçãoimobiliária", "comissão", "vendercasa", "imobiliário", "infoimobiliária"], True,
    "Mediação com exclusividade: quando é devida a comissão")

D["20270101c"] = C("A ou B", "A OU B · ARRENDAR OU COMPRAR", "O QUE DIZ O IDEALISTA", "Fonte: idealista/news (9/12/2026), via Info Imobiliária (15/12/2026). T2, 3.º trimestre de 2026.", [
    [("h", "Comprar sai 16% mais barato do que arrendar?", 70), ("p", "Em média nacional.", 46)],
    [("pair", ("PRESTAÇÃO", "1 205 €"), ("RENDA", "1 431 €"))],
    [("card", "O SENÃO", "Cerca de 62 717 € de poupanças: 10% de entrada mais 10% de despesas.")],
    [("card", "OS PRESSUPOSTOS", "Crédito a 30 anos, taxa fixa de 3,03% e financiamento de 90% do preço.")],
    END("Compara o teu caso."),
])
add("20270101c", "13:30", "carrossel", "Comprar ou arrendar um T2: o que diz o idealista", "idealista/news (9/12/2026), via Info Imobiliária, «Comprar casa sai 16% mais barato do que arrendar» (15/12/2026).", [
    "Comprar sai 16% mais barato do que arrendar? Em média nacional, sim.",
    "Prestação de 1 205 € contra renda de 1 431 € num T2.",
    "Mas exige cerca de 62 717 € de poupanças: 10% de entrada e 10% de despesas.",
    "Pressupostos: crédito a 30 anos, taxa fixa de 3,03% e financiamento de 90%.",
    "Em Lisboa e no Porto, comprar já custa mais por mês do que arrendar."],
    ["arrendarouacomprar", "idealista", "comprarcasa", "rendas", "infoimobiliária"], False)

D["20270101i"] = I("Dado", "O DADO · CRÉDITO", "Fonte: idealista/news (9/12/2026), via Info Imobiliária. Exemplo calculado por nós: 225 000 €, 30 anos, 3,03%.", [
    ("h", "No 1.º ano da prestação, para onde vai o dinheiro?", 68), ("pair", ("JUROS", "6 753 €"), ("CAPITAL", "4 674 €")),
    ("pn", "Prestação de cerca de 952 €: 11 427 € no primeiro ano.", 44), ("p", "No início, a maior parte da prestação são juros.", 38)])
add("20270101i", "17:45", "imagem", "1.º ano do crédito: 6 753 € de juros e 4 674 € de capital", "idealista/news (9/12/2026), via Info Imobiliária, «Comprar casa sai 16% mais barato do que arrendar» (15/12/2026). Exemplo calculado por nós.", [
    "No primeiro ano do crédito, para onde vai a prestação?",
    "Exemplo: 225 000 € a 30 anos, taxa fixa de 3,03%. Prestação de cerca de 952 €.",
    "Primeiro ano: 11 427 € pagos, 6 753 € de juros e 4 674 € de capital.",
    "No início, a maior parte da prestação são juros."],
    ["créditohabitação", "juros", "prestação", "comprarcasa", "infoimobiliária"], False)

# ================= SÁB 2/1 =================
D["20270102v1"] = V("Guia", "GUIA · ARRENDAR", "Fonte: ECO, 12/5/2026. Informação geral. Confirma as condições com o IHRU.", [
    [("h", "Arrendamento acessível: o que é o RSAA", 74), ("p", "Em vigor desde 1 de junho de 2026.", 46)],
    [("card", "A RENDA", "Até 80% da mediana de €/m² do concelho.")],
    [("card", "O PRAZO", "Contrato de, pelo menos, três anos (ou três meses em residência temporária).")],
    [("card", "O INCENTIVO", "Isenção de IRS ou IRC sobre as rendas. A adesão é feita através do IHRU.")],
    [("pn", "Substitui o Programa de Apoio ao Arrendamento de 2019.", 50)],
], ("Confirma com o IHRU.", "Calculadora arrendar ou comprar"))
add("20270102v1", "09:40", "video", "Arrendamento acessível: o que é o RSAA",
    "ECO, «O pacote fiscal da habitação explicado em 13 pontos» (12/5/2026).", [
    "Arrendamento acessível: o que é o RSAA?",
    "É o Regime Simplificado de Arrendamento Acessível, em vigor desde 1 de junho de 2026.",
    "A renda não pode passar 80% da mediana de €/m² do concelho.",
    "O contrato tem, pelo menos, três anos. As rendas têm isenção de IRS ou IRC.",
    "A adesão faz-se através do IHRU."],
    ["arrendamentoacessível", "RSAA", "senhorios", "arrendamento", "infoimobiliária"], True,
    "Arrendamento acessível: o que é o RSAA e como funciona")

D["20270102v2"] = V("Conta", "A CONTA DA SEMANA · CRÉDITO", "Fonte: Info Imobiliária, «Prestação da casa em atraso» (11/12/2026), com o Banco de Portugal.", [
    [("h", "A comissão por prestação em atraso", 84), ("p", "Quanto pode cobrar o banco?", 46)],
    [("card", "O LIMITE", "4% da prestação em falta, com mínimo de 12 € e máximo de 150 €.")],
    [("pair", ("PRESTAÇÃO DE 100 €", "12 €"), ("PRESTAÇÃO DE 650 €", "26 €"))],
    [("card", "UMA VEZ POR PRESTAÇÃO", "Só uma vez por cada prestação vencida e não paga, mesmo que o atraso continue.")],
    [("pn", "Confirma os valores em vigor no preçário do teu banco.", 48)],
], ("Confirma o preçário.", "Calculadora de crédito habitação"))
add("20270102v2", "14:20", "video", "Prestação em atraso: a comissão máxima do banco",
    "Info Imobiliária, «Prestação da casa em atraso: o que acontece e o que o banco pode cobrar» (11/12/2026), com o Banco de Portugal. Exemplo calculado por nós.", [
    "Falhaste uma prestação? A comissão do banco tem limites.",
    "É de 4% da prestação em falta, com mínimo de 12 € e máximo de 150 €.",
    "Numa prestação de 650 €, são 26 €. Numa de 100 €, o mínimo de 12 €.",
    "Só pode ser cobrada uma vez por cada prestação em falta.",
    "Confirma os valores no preçário do teu banco."],
    ["créditohabitação", "prestaçãoematraso", "banco", "imobiliário", "infoimobiliária"], True,
    "Prestação em atraso: quanto pode cobrar o banco de comissão")

D["20270102v3"] = V("Notícia", "O QUE MUDA · IMPOSTOS", "Fonte: Santander e Dinheiro Vivo. Valores do OE2027. Confirma a publicação final.", [
    [("h", "IMT: isenção da habitação própria sobe", 80), ("p", "Segundo o OE2027.", 46)],
    [("pair", ("ISENÇÃO EM 2026", "106 346 €"), ("ISENÇÃO EM 2027", "108 792 €"))],
    [("card", "A ATUALIZAÇÃO", "É de 2,3%: 106 346 € × 1,023.")],
    [("card", "IMT JOVEM", "Segundo a mesma informação, a isenção total passa a abranger imóveis até 338 141 €.")],
    [("pn", "O decreto do OE2027 seguiu para Belém a 15 de dezembro.", 48)],
], ("Confirma a versão publicada.", "Calculadora do IMT"))
add("20270102v3", "19:50", "video", "IMT em 2027: a isenção da habitação própria sobe para 108 792 €",
    "Santander (25/11/2026) e Dinheiro Vivo (8/10/2026), sobre o OE2027. Decreto enviado para Belém a 15/12/2026, segundo a Forbes Portugal. Atualização de 2,3% verificada por nós.", [
    "IMT em 2027: o limite de isenção da habitação própria permanente sobe.",
    "De 106 346 € para 108 792 €, uma atualização de 2,3%.",
    "Para o IMT Jovem, a isenção total passa a abranger imóveis até 338 141 €.",
    "São valores do OE2027, aprovado a 24 de novembro.",
    "O decreto seguiu para Belém a 15 de dezembro. Confirma a versão publicada."],
    ["IMT", "OE2027", "comprarcasa", "impostos", "infoimobiliária"], True,
    "IMT em 2027: a isenção da habitação própria sobe para 108 792 €")

D["20270102c"] = C("Guia", "GUIA · CRÉDITO", "PRESTAÇÃO EM ATRASO", "Fonte: Info Imobiliária, «Prestação da casa em atraso» (11/12/2026), com o Banco de Portugal. Informação geral.", [
    [("h", "Prestação em atraso: o que o banco pode cobrar", 74), ("p", "Só três coisas, e mais nenhuma.", 46)],
    [("card", "JUROS DE MORA", "A taxa do contrato mais uma sobretaxa máxima de 3 pontos percentuais, só sobre a prestação em falta.")],
    [("card", "UMA COMISSÃO", "Até 4% da prestação em falta, entre 12 € e 150 €, uma vez por prestação.")],
    [("card", "DESPESAS DE TERCEIROS", "Só as que o banco pagou por tua conta, com prova documental.")],
    END("Avisa o banco logo no início."),
])
add("20270102c", "11:20", "carrossel", "Prestação em atraso: as 3 únicas coisas que o banco pode cobrar", "Info Imobiliária, «Prestação da casa em atraso: o que acontece e o que o banco pode cobrar» (11/12/2026), com o Banco de Portugal.", [
    "Prestação em atraso: o que o banco pode cobrar.",
    "Juros de mora: a taxa do contrato mais, no máximo, 3 pontos percentuais.",
    "Uma comissão de até 4% da prestação em falta, entre 12 € e 150 €, uma vez por prestação.",
    "Despesas pagas a terceiros, só com prova documental.",
    "Qualquer outra comissão ligada ao atraso está proibida."],
    ["créditohabitação", "prestaçãoematraso", "PERSI", "imobiliário", "infoimobiliária"], True)

D["20270102i"] = I("Dado", "O DADO · IMPOSTOS", "Fonte: ECO, 12/5/2026, e Executive Digest. Pacote fiscal da habitação.", [
    ("h", "IMT para não residentes", 84), ("num", "7,5%", 150),
    ("pn", "Taxa fixa, sem isenções, segundo o pacote fiscal da habitação.", 44), ("p", "Ficam de fora quem se tornar residente fiscal nos dois anos seguintes à compra.", 38)])
add("20270102i", "16:10", "imagem", "IMT para não residentes: taxa fixa de 7,5%", "ECO, «O pacote fiscal da habitação explicado em 13 pontos» (12/5/2026), e Executive Digest (12/5/2026).", [
    "IMT para não residentes: taxa fixa de 7,5%, sem isenções.",
    "Fica de fora quem se tornar residente fiscal nos dois anos seguintes à compra.",
    "Fica de fora também quem arrendar a renda moderada nas condições previstas.",
    "Confirma o teu caso com um contabilista."],
    ["IMT", "nãoresidentes", "impostos", "comprarcasa", "infoimobiliária"])

# ================= DOM 3/1 =================
D["20270103v1"] = V("Guia", "GUIA · CASA E VIDA", "Fonte: Info Imobiliária, «Janelas eficientes» (15/12/2026), com a DECO PROteste.", [
    [("h", "Janelas: que caixilho escolher?", 84)],
    [("card", "ALUMÍNIO", "O mais usado. Sem corte térmico conduz muito o calor. Com corte térmico melhora bastante.")],
    [("card", "PVC", "Bom isolamento térmico e acústico. Pode igualar a madeira se tiver várias câmaras.")],
    [("card", "MADEIRA", "Desempenho energético elevado e dura muitos anos com manutenção cuidada.")],
    [("pn", "As janelas de correr são a pior opção. A DECO PROteste recomenda as oscilobatentes.", 44)],
], ("Pede a etiqueta CLASSE+.", "Mais dicas no site"))
add("20270103v1", "10:10", "video", "Janelas: alumínio, PVC ou madeira",
    "Info Imobiliária, «Janelas eficientes: como escolher e quando compensa trocar as janelas de casa» (15/12/2026), com a DECO PROteste.", [
    "Janelas: que caixilho escolher?",
    "Alumínio: o mais usado. Sem corte térmico conduz muito o calor.",
    "PVC: bom isolamento térmico e acústico, sobretudo com várias câmaras.",
    "Madeira: desempenho energético elevado, com manutenção cuidada.",
    "As janelas de correr são a pior opção. A DECO PROteste recomenda as oscilobatentes."],
    ["janelas", "eficiênciaenergética", "casaevida", "dicasdecasa", "infoimobiliária"], False,
    "Janelas: alumínio, PVC ou madeira, qual escolher")

D["20270103v2"] = V("Notícia", "O QUE MUDA · JOVENS", "Fonte: Santander (25/11/2026), sobre o OE2027. Confirma a versão publicada.", [
    [("h", "IRS Jovem em 2027", 90), ("p", "Segundo o resumo do OE2027.", 46)],
    [("card", "O QUE SE MANTÉM", "O IRS Jovem mantém-se em 2027 para quem tem até 35 anos.")],
    [("card", "O LIMITE", "Segundo a Santander, o limite é de 55 vezes o IAS.")],
    [("card", "OUTROS APOIOS", "O IMT Jovem tem continuidade e a garantia pública pode alargar-se à construção, segundo as fontes.")],
    [("pn", "O decreto do OE2027 seguiu para Belém a 15 de dezembro.", 48)],
], ("Confirma a versão publicada.", "Calculadora do IMT"))
add("20270103v2", "13:50", "video", "IRS Jovem em 2027: o que se mantém",
    "Santander, «Orçamento do Estado 2027» (25/11/2026), e Dinheiro Vivo (8/10/2026). Decreto enviado para Belém a 15/12/2026, segundo a Forbes Portugal.", [
    "IRS Jovem em 2027: o que se mantém.",
    "Segundo a Santander, o IRS Jovem mantém-se em 2027 para quem tem até 35 anos.",
    "O limite indicado é de 55 vezes o IAS.",
    "O IMT Jovem também tem continuidade em 2027.",
    "O decreto do OE2027 seguiu para Belém a 15 de dezembro. Confirma a versão publicada."],
    ["IRSjovem", "OE2027", "jovens", "impostos", "infoimobiliária"], True,
    "IRS Jovem em 2027: o que se mantém segundo o resumo do OE2027")

D["20270103v3"] = V("Pergunta", "PERGUNTA DA SEMANA · ARRENDAR", "Fonte: Info Imobiliária, «Como terminar o contrato de arrendamento como inquilino» (13/12/2026).", [
    [("h", "Quando não pagas as rendas do aviso em falta?", 72)],
    [("card", "DESEMPREGO INVOLUNTÁRIO", "Se a saída resulta de desemprego involuntário.")],
    [("card", "INCAPACIDADE", "Se resulta de incapacidade permanente para o trabalho.")],
    [("card", "MORTE", "Da morte do arrendatário ou de pessoa que vivia com ele em economia comum há mais de um ano.")],
    [("pn", "Nos outros casos, pagas as rendas do período de aviso em falta.", 50)],
], ("Guarda a prova do motivo.", "Mais dicas no site"))
add("20270103v3", "20:35", "video", "Aviso em falta: quando não pagas as rendas do período",
    "Info Imobiliária, «Como terminar o contrato de arrendamento como inquilino: prazos e aviso» (13/12/2026), com os artigos 1098.º e 1100.º do Código Civil.", [
    "Avisaste o senhorio fora de prazo? Em regra, pagas as rendas do período em falta.",
    "Não pagas se a saída resulta de desemprego involuntário.",
    "Nem de incapacidade permanente para o trabalho.",
    "Nem da morte do arrendatário ou de pessoa que vivia com ele em economia comum há mais de um ano.",
    "Guarda a prova do motivo."],
    ["arrendamento", "inquilino", "contratodearrendamento", "imobiliário", "infoimobiliária"], True,
    "Aviso fora de prazo: quando não pagas as rendas em falta")

D["20270103c"] = C("Guia", "GUIA · CASA E VIDA", "JANELAS EFICIENTES", "Fonte: Info Imobiliária, «Janelas eficientes» (15/12/2026), com a ADENE e a DECO PROteste. Informação geral.", [
    [("h", "Janelas eficientes: o que olhar", 82), ("p", "Vidro, caixilho e instalação.", 46)],
    [("card", "O VIDRO", "O duplo isola melhor do que o simples. O baixo-emissivo conserva o calor no inverno.")],
    [("card", "A ABERTURA", "As oscilobatentes isolam melhor. As de correr são a pior opção.")],
    [("card", "OS NÚMEROS", "Etiqueta CLASSE+ de F a A+, Uw abaixo de 2 W/m²K e boa permeabilidade ao ar.")],
    END("Uma instalação errada estraga a janela."),
])
add("20270103c", "12:20", "carrossel", "Janelas eficientes: vidro, abertura e números a pedir", "Info Imobiliária, «Janelas eficientes: como escolher e quando compensa trocar as janelas de casa» (15/12/2026), com a ADENE e a DECO PROteste.", [
    "Janelas eficientes: o que olhar.",
    "O vidro duplo isola melhor do que o simples. O baixo-emissivo conserva o calor no inverno.",
    "As oscilobatentes isolam melhor. As janelas de correr são a pior opção.",
    "Pede a etiqueta CLASSE+ e, sem ela, o Uw, de preferência abaixo de 2 W/m²K.",
    "Uma instalação errada estraga o desempenho mesmo numa boa janela."],
    ["janelas", "eficiênciaenergética", "casaevida", "dicasdecasa", "infoimobiliária"], False)

D["20270103i"] = I("Dado", "O DADO · MERCADO", "Fonte: idealista, via Info Imobiliária (7/12/2026). Preço mediano pedido em novembro de 2026.", [
    ("h", "Preço pedido por m² em novembro", 80), ("pair", ("LISBOA", "6 235 €"), ("PORTO", "4 349 €")),
    ("pn", "A média nacional foi de 3 273 €/m², um novo máximo.", 44), ("p", "São preços de anúncio, não de escritura.", 38)])
add("20270103i", "15:40", "imagem", "Preço pedido por m²: Lisboa 6 235 € e Porto 4 349 €", "idealista, via Info Imobiliária, «Preço pedido das casas sobe para 3.273 €/m² em novembro» (7/12/2026).", [
    "Preço mediano pedido por m² em novembro de 2026.",
    "Lisboa: 6 235 €. Porto: 4 349 €.",
    "A média nacional foi de 3 273 €/m², um novo máximo.",
    "São preços de anúncio, não de escritura."],
    ["preçodascasas", "idealista", "mercadoimobiliário", "comprarcasa", "infoimobiliária"], False)

verifica(P)
