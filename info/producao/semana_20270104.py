# Info Imobiliária - 4 a 10/1/2027. Factos lidos nos artigos publicados do site (11/11 a 27/12/2026); DL 233/2026 conferido na Fieldfisher; contas verificadas abaixo.
from modelos import V, C, I, END
from plano_comum import novo_P, verifica

# comissão de 5% (sem IVA)
assert [p * .05 for p in (150000, 200000, 300000)] == [7500, 10000, 15000]
# quota de condomínio: 12 000 € por ano, fração de 85 ‰, fundo de reserva de 10%
_q = 12000 * 85 / 1000; _f = _q * .10
assert _q == 1020 and _f == 102 and _q + _f == 1122 and (_q + _f) / 12 == 93.5
assert 93.5 * 5 == 467.5 and 93.5 * 6 == 561 and 467.5 < 537.13 < 561
# IMI Familiar
assert 100000 * .003 == 300 and 300 - 30 == 270
assert 150000 * .003 == 450 and 450 - 70 == 380
assert round(120000 * .0035) == 420 and 420 - 140 == 280 and 140 / 420 == 1 / 3
# certificado energético: registo mais IVA a 23%
assert round(28 * 1.23, 2) == 34.44 and round(65 * 1.23, 2) == 79.95
# mais-valia de casa herdada
assert 210000 - 120000 - 6000 == 84000 and 84000 / 3 == 28000
assert 210000 / 3 == 70000 and 120000 / 3 == 40000 and 6000 / 3 == 2000 and 70000 - 40000 - 2000 == 28000
# herança indivisa (exemplo hipotético)
assert 300000 / 3 == 100000

D = {}
P, add = novo_P()

# ================= SEG 4/1 =================
D["20270104v1"] = V("Conta", "A CONTA DA SEMANA · VENDER", "Fonte: Info Imobiliária (27/12/2026), com a CGD. Exemplo calculado por nós.", [
    [("h", "Vender sem agente: quanto poupas?", 84), ("p", "Referência de 5% de comissão, sem IVA.", 46)],
    [("pair", ("CASA DE 150 000 €", "7 500 €"), ("CASA DE 200 000 €", "10 000 €"))],
    [("card", "CASA DE 300 000 €", "A comissão de referência seria de 15 000 €, a que acresce IVA.")],
    [("pn", "Cada agência fixa o seu valor no contrato. O teu caso pode ser diferente.", 44)],
    [("pn", "Poupas a comissão, mas passas a fazer tu o trabalho todo.", 46)],
], ("Faz as contas antes de decidir.", "Calculadora de mais-valias"))
add("20270104v1", "09:30", "video", "Vender sem agente: 5% de comissão em 150 000 €, 200 000 € e 300 000 €",
    "Info Imobiliária, «Vender casa sem agente imobiliário: compensa mesmo?» (27/12/2026), com a CGD. Exemplo calculado por nós.", [
    "Vender casa sem agente: quanto poupas?",
    "Como referência, a CGD indica cerca de 5% do preço de venda, mais IVA.",
    "Casa de 150 000 €: 7 500 €. Casa de 200 000 €: 10 000 €. Casa de 300 000 €: 15 000 €.",
    "Cada agência fixa o valor no contrato, por isso o teu caso pode ser diferente.",
    "Poupas a comissão, mas passas a tratar tu do preço, do anúncio, das visitas e da papelada."],
    ["vendercasa", "comissão", "mediaçãoimobiliária", "imobiliário", "infoimobiliária"], True,
    "Vender casa sem agente: quanto poupas de comissão")

D["20270104c"] = C("Guia", "GUIA · OBRAS", "OBRAS SEM LICENÇA", "Fonte: Info Imobiliária (23/12/2026), com o Decreto-Lei n.º 108/2026. Informação geral.", [
    [("h", "Obras em casa sem licença", 84), ("p", "O que a isenção cobre desde 1/10/2026.", 46)],
    [("card", "CONSERVAÇÃO", "Reparar o telhado, pintar ou recuperar uma fachada sem a alterar.")],
    [("card", "POR DENTRO", "Mudar divisórias não estruturais e renovar a cozinha ou a casa de banho.")],
    [("card", "PEQUENAS CONSTRUÇÕES", "Anexo até 10 m² e 2,2 m de altura, sem confinar com a via pública.")],
    END("Confirma o regulamento da tua câmara."),
])
add("20270104c", "11:30", "carrossel", "Obras sem licença: o que cabe na isenção", "Info Imobiliária, «Obras em casa sem licença: o que podes fazer e o que arriscas» (23/12/2026), com o Decreto-Lei n.º 108/2026.", [
    "Obras em casa sem licença: o que cabe na isenção desde 1 de outubro de 2026.",
    "Conservação: reparar o telhado, pintar ou recuperar uma fachada sem a alterar.",
    "Por dentro: mudar divisórias não estruturais e renovar a cozinha ou a casa de banho.",
    "Pequenas construções: um anexo até 10 m² e 2,2 m de altura, sem confinar com a via pública.",
    "O teu município pode ter limites mais apertados. Confirma o regulamento da tua câmara."],
    ["obras", "licença", "casaevida", "imobiliário", "infoimobiliária"], True)

D["20270104v2"] = V("Conta", "A CONTA DA SEMANA · CONDOMÍNIO", "Fonte: Info Imobiliária (25/12/2026). Exemplo calculado por nós, com valores inventados.", [
    [("h", "Quanto pagas de condomínio?", 84), ("p", "Prédio com 12 000 € de despesas comuns por ano.", 44)],
    [("card", "A PERMILAGEM", "A tua fração pesa 85 ‰ no prédio: 85 ‰ de 12 000 € são 1 020 € por ano.")],
    [("card", "O FUNDO DE RESERVA", "Soma 10% da tua quota-parte: 102 € por ano.")],
    [("num", "93,50 €", 140), ("p", "por mês: 1 122 € ÷ 12.", 46)],
    [("pn", "A tua quota depende do orçamento aprovado e da tua permilagem.", 44)],
], ("Pede o orçamento ao administrador.", "Lê o artigo no site"))
add("20270104v2", "14:15", "video", "Quota de condomínio: fração de 85 ‰ paga 93,50 € por mês",
    "Info Imobiliária, «Quota de condomínio: como se calcula e o que é o fundo de reserva» (25/12/2026). Exemplo calculado por nós, com valores inventados.", [
    "Como se calcula a quota de condomínio?",
    "Pela permilagem da fração aplicada ao orçamento anual das despesas comuns.",
    "Exemplo: despesas de 12 000 € por ano e fração de 85 ‰ dão 1 020 €.",
    "Somas o fundo de reserva, de pelo menos 10%: 102 €. Total de 1 122 € por ano, ou 93,50 € por mês.",
    "A tua quota depende do orçamento aprovado e da tua permilagem."],
    ["condomínio", "quotas", "fundoderreserva", "imobiliário", "infoimobiliária"], False,
    "Quota de condomínio: como se calcula, com um exemplo")

D["20270104i"] = I("Dado", "O DADO · VENDER", "Fonte: Info Imobiliária (22/12/2026), com o Decreto-Lei n.º 101-D/2020 e a ADENE.", [
    ("h", "Certificado energético: validade", 76), ("num", "10 anos", 130),
    ("pn", "É a validade para uma casa de habitação. Um certificado emitido em dezembro de 2026 vale até dezembro de 2036.", 40), ("p", "Pode ser atualizado dentro do prazo, mas a validade não aumenta.", 36)])
add("20270104i", "16:40", "imagem", "Certificado energético: validade de 10 anos", "Info Imobiliária, «Certificado energético: quando é obrigatório, quanto custa e quanto dura» (22/12/2026), com o Decreto-Lei n.º 101-D/2020 e a ADENE.", [
    "Certificado energético: vale 10 anos numa casa de habitação.",
    "Um certificado emitido em dezembro de 2026 vale até dezembro de 2036.",
    "Podes pedir uma atualização dentro do prazo, mas a validade não aumenta.",
    "Se mudaste janelas ou equipamentos, a classe pode melhorar."],
    ["certificadoenergético", "vendercasa", "arrendar", "imobiliário", "infoimobiliária"], False)

D["20270104v3"] = V("Notícia", "O QUE MUDA · HERANÇAS", "Fonte: Fieldfisher e Info Imobiliária (26/12/2026). Decreto-Lei n.º 233/2026, de 18 de dezembro.", [
    [("h", "Heranças: venda sem acordo", 84), ("p", "Novo regime desde 1 de janeiro de 2027.", 46)],
    [("card", "O QUE MUDA", "Um herdeiro pode pedir ao tribunal a venda de um imóvel da herança indivisa.")],
    [("card", "QUANDO", "Em regra, dois anos depois de a herança se abrir.")],
    [("card", "HERANÇAS JÁ ABERTAS", "Se ainda não foram partilhadas, os dois anos contam a partir de 1 de janeiro de 2027.")],
    [("pn", "Há exclusões e proteções. Confirma o teu caso com um advogado.", 46)],
], ("Fala cedo com os herdeiros.", "Lê o artigo no site"))
add("20270104v3", "20:10", "video", "Heranças: um herdeiro pode pedir a venda, a partir de 1 de janeiro de 2027",
    "Fieldfisher, «Heranças indivisas: novo regime facilita a venda judicial de imóveis», e Info Imobiliária, «Vender casa herdada» (26/12/2026). Decreto-Lei n.º 233/2026, de 18/12.", [
    "Herança por partilhar? Há um novo regime desde 1 de janeiro de 2027.",
    "Um herdeiro pode pedir ao tribunal a venda de um imóvel da herança indivisa.",
    "Em regra, só depois de dois anos sobre a abertura da herança.",
    "Nas heranças já abertas e não partilhadas, os dois anos contam a partir de 1 de janeiro de 2027.",
    "Há exclusões e proteções. Confirma o teu caso com um advogado."],
    ["heranças", "herdeiros", "vendercasa", "imobiliário", "infoimobiliária"], True,
    "Heranças indivisas: um herdeiro pode pedir a venda do imóvel")

# ================= TER 5/1 =================
D["20270105v1"] = V("Notícia", "O QUE SABER · IMPOSTOS", "Fonte: Info Imobiliária (24/12/2026), com o Código do IMI, artigo 112.º-A.", [
    [("h", "IMI Familiar: quanto desconto?", 84), ("p", "Só nos municípios que o aplicam.", 46)],
    [("pair", ("1 DEPENDENTE", "30 €"), ("2 DEPENDENTES", "70 €"))],
    [("card", "3 OU MAIS DEPENDENTES", "Dedução de 140 € no IMI da casa onde vives.")],
    [("card", "QUEM DECIDE", "A assembleia municipal. Há concelhos sem desconto.")],
    [("pn", "Não precisas de pedir: a Autoridade Tributária verifica.", 46)],
], ("Confirma o teu município.", "Tabela do IMI 2026"))
add("20270105v1", "10:10", "video", "IMI Familiar: 30 €, 70 € ou 140 € de desconto por dependentes",
    "Info Imobiliária, «IMI Familiar: quanto desconto tens por filho e como saber se o teu município aplica» (24/12/2026), com o artigo 112.º-A do Código do IMI.", [
    "IMI Familiar: quanto desconto tens?",
    "Nos municípios que o aplicam: 30 € com um dependente, 70 € com dois e 140 € com três ou mais.",
    "O desconto é fixo e retira-se ao IMI da casa onde vives.",
    "Quem decide é a assembleia municipal. Há concelhos que não dão nada.",
    "Não precisas de pedir: a Autoridade Tributária verifica as condições."],
    ["IMI", "IMIFamiliar", "impostos", "imobiliário", "infoimobiliária"], True,
    "IMI Familiar: 30, 70 ou 140 € de desconto por dependentes")

D["20270105c"] = C("Passo a passo", "PASSO A PASSO · VENDER", "VENDER CASA HERDADA", "Fonte: Info Imobiliária, «Vender casa herdada» (26/12/2026). Informação geral.", [
    [("h", "Vender uma casa herdada", 84), ("p", "Quatro passos pela ordem real.", 46)],
    [("card", "1. HERDEIROS", "Habilitação de herdeiros, num cartório, no Espaço Óbito ou no balcão de Heranças do IRN.")],
    [("card", "2. QUEM ASSINA", "Herança por partilhar: todos os herdeiros, presentes ou com procuração.")],
    [("card", "3. DOCUMENTOS", "Caderneta predial, certidão do registo predial, licença de utilização e certificado energético.")],
    END("Guarda a participação do Imposto do Selo."),
])
add("20270105c", "12:00", "carrossel", "Vender casa herdada: os passos pela ordem real", "Info Imobiliária, «Vender casa herdada: o que tratar antes, quem assina e que impostos pagas» (26/12/2026).", [
    "Vender uma casa herdada: os passos pela ordem real.",
    "1. Habilitação de herdeiros, num cartório, no Espaço Óbito ou no balcão de Heranças do IRN.",
    "2. Herança por partilhar: todos os herdeiros assinam, presentes ou com procuração.",
    "3. Junta a caderneta predial, a certidão do registo predial, a licença de utilização e o certificado energético.",
    "Guarda a participação do Imposto do Selo: tem o valor que serve de base à mais-valia."],
    ["vendercasa", "heranças", "herdeiros", "imobiliário", "infoimobiliária"], True)

D["20270105v2"] = V("Pergunta", "PERGUNTA DA SEMANA · OBRAS", "Fonte: Info Imobiliária (23/12/2026), com o Decreto-Lei n.º 108/2026. Informação geral.", [
    [("h", "Posso fazer um anexo sem licença?", 84)],
    [("card", "ALTURA", "Até 2,2 m, ou a altura do rés do chão do edifício principal.")],
    [("card", "ÁREA", "Até 10 m², sem confinar com a via pública.")],
    [("card", "AVISO", "Informa a câmara até cinco dias antes de começar e afixa o aviso no local.")],
    [("pn", "O teu município pode fixar limites mais apertados.", 46)],
], ("Confirma na tua câmara.", "Lê o artigo no site"))
add("20270105v2", "14:00", "video", "Anexo no quintal sem licença: 10 m² e 2,2 m de altura",
    "Info Imobiliária, «Obras em casa sem licença: o que podes fazer e o que arriscas» (23/12/2026), com o Decreto-Lei n.º 108/2026.", [
    "Posso fazer um anexo no quintal sem licença?",
    "Sim, se tiver até 2,2 m de altura, até 10 m² e não confinar com a via pública.",
    "Em alternativa à altura, conta a do rés do chão do edifício principal.",
    "Informa a câmara até cinco dias antes de começar e afixa o aviso no local.",
    "O teu município pode fixar limites mais apertados. Confirma o regulamento."],
    ["obras", "anexo", "licença", "casaevida", "infoimobiliária"], True,
    "Anexo no quintal sem licença: os limites de área e altura")

D["20270105i"] = I("Dado", "O DADO · CONDOMÍNIO", "Fonte: Info Imobiliária (25/12/2026). Regime da propriedade horizontal, Lei n.º 8/2022.", [
    ("h", "Fundo comum de reserva", 80), ("num", "10%", 140),
    ("pn", "É o mínimo que cada condómino paga, calculado sobre a sua quota-parte nas restantes despesas.", 40), ("p", "O dinheiro fica depositado num banco.", 38)])
add("20270105i", "16:20", "imagem", "Fundo de reserva do condomínio: pelo menos 10%", "Info Imobiliária, «Quota de condomínio: como se calcula e o que é o fundo de reserva» (25/12/2026), com a Lei n.º 8/2022.", [
    "Fundo comum de reserva: obrigatório em todos os condomínios.",
    "Cada condómino paga, pelo menos, 10% da sua quota-parte nas restantes despesas.",
    "O dinheiro tem de estar depositado num banco e serve para a conservação do edifício.",
    "Pergunta ao administrador quanto tem o fundo antes de comprares."],
    ["condomínio", "fundoderreserva", "comprarcasa", "imobiliário", "infoimobiliária"], False)

D["20270105v3"] = V("Erro comum", "ERRO COMUM · VENDER", "Fonte: Info Imobiliária (27/12/2026), com a CGD.", [
    [("h", "Vender sem agente e esquecer isto", 84)],
    [("card", "O ERRO", "Achar que poupar a comissão é lucro limpo.")],
    [("card", "O QUE ESQUECES", "Segundo a CGD, a comissão da imobiliária, com fatura, pode ser deduzida às mais-valias.")],
    [("card", "SEM AGENTE", "Não tens essa despesa para deduzir. E passas a pagar publicidade.")],
    [("pn", "Simula a mais-valia antes de decidires.", 50)],
], ("Faz a conta completa.", "Calculadora de mais-valias"))
add("20270105v3", "19:40", "video", "Erro comum: vender sem agente e pensar que a poupança é toda lucro",
    "Info Imobiliária, «Vender casa sem agente imobiliário: compensa mesmo?» (27/12/2026), com a CGD.", [
    "Erro comum: achar que vender sem agente é poupar a comissão toda.",
    "Segundo a CGD, a comissão da imobiliária, com fatura, pode ser deduzida ao ganho nas mais-valias.",
    "Sem agência, não tens essa despesa para deduzir.",
    "E passas a suportar custos como a publicidade.",
    "Simula a mais-valia na calculadora do site antes de decidires."],
    ["vendercasa", "maisvalias", "errocomum", "imobiliário", "infoimobiliária"], True,
    "Erro comum: vender sem agente e esquecer a dedução da comissão")

# ================= QUA 6/1 =================
D["20270106v1"] = V("Conta", "A CONTA DA SEMANA · VENDER", "Fonte: ADENE e Info Imobiliária (22/12/2026). IVA a 23%. Exemplo calculado por nós.", [
    [("h", "Quanto custa o registo do certificado?", 80), ("p", "Sem os honorários do perito.", 46)],
    [("card", "T0 OU T1", "28 € de registo, mais IVA a 23%.")],
    [("num", "34,44 €", 130), ("p", "é o registo de um T1 com IVA.", 44)],
    [("card", "T6 OU SUPERIOR", "65 € mais IVA a 23% dão 79,95 €.")],
    [("pn", "Os honorários do perito são livres. Pede vários orçamentos.", 46)],
], ("Trata dele antes do anúncio.", "Documentos para vender casa"))
add("20270106v1", "09:20", "video", "Certificado energético: registo de 34,44 € num T1 e 79,95 € num T6",
    "Info Imobiliária, «Certificado energético: quando é obrigatório, quanto custa e quanto dura» (22/12/2026), com a ADENE e a DECO PROteste. Exemplo calculado por nós.", [
    "Quanto custa o registo do certificado energético?",
    "De 28 € (T0 e T1) a 65 € (T6 ou superior), mais IVA.",
    "Com IVA a 23%: 34,44 € num T1 e 79,95 € num T6.",
    "A isto somas os honorários do perito, que são livres.",
    "Pede orçamentos a vários peritos e confirma o valor em vigor em sce.pt."],
    ["certificadoenergético", "vendercasa", "arrendar", "imobiliário", "infoimobiliária"], False,
    "Certificado energético: quanto custa o registo, com IVA")

D["20270106c"] = C("Guia", "GUIA · IMPOSTOS", "IMI FAMILIAR", "Fonte: Info Imobiliária (24/12/2026), com o Portal das Finanças. Informação geral.", [
    [("h", "O teu município aplica o IMI Familiar?", 76), ("p", "Vê em quatro passos.", 46)],
    [("card", "PASSO 1", "Entra no Portal das Finanças e pesquisa «Consultar taxas do município».")],
    [("card", "PASSO 2", "Escolhe o ano do imposto, o distrito do imóvel e o teu concelho.")],
    [("card", "PASSO 3", "Na coluna «Dedução fixa por agregado», clica em «+Info».")],
    END("Sem «+Info», o município não aplica."),
])
add("20270106c", "11:10", "carrossel", "IMI Familiar: como saber se o teu município aplica", "Info Imobiliária, «IMI Familiar: quanto desconto tens por filho e como saber se o teu município aplica» (24/12/2026).", [
    "O teu município aplica o IMI Familiar? Vê em quatro passos.",
    "Entra no Portal das Finanças e pesquisa «Consultar taxas do município».",
    "Escolhe o ano do imposto, o distrito do imóvel e o teu concelho.",
    "Na coluna «Dedução fixa por agregado», clica em «+Info».",
    "Se não existir essa ligação, o município não atribui o desconto."],
    ["IMI", "IMIFamiliar", "impostos", "imobiliário", "infoimobiliária"], True)

D["20270106v2"] = V("Conta", "A CONTA DA SEMANA · IMPOSTOS", "Fonte: Info Imobiliária (26/12/2026), com o artigo 45.º do Código do IRS. Exemplo calculado por nós.", [
    [("h", "Mais-valia de uma casa herdada", 80), ("p", "Casa de três irmãos.", 46)],
    [("card", "OS NÚMEROS", "Venda por 210 000 €. Valor no Selo: 120 000 €. Despesas: 6 000 €.")],
    [("num", "84 000 €", 140), ("p", "de ganho: 210 000 € − 120 000 € − 6 000 €.", 42)],
    [("card", "POR IRMÃO", "Um terço: 28 000 € de ganho a cada um.")],
    [("pn", "O imposto depende do IRS de cada herdeiro. Simula.", 46)],
], ("Simula com os teus números.", "Calculadora de mais-valias"))
add("20270106v2", "13:40", "video", "Casa herdada vendida por 210 000 €: ganho de 84 000 €",
    "Info Imobiliária, «Vender casa herdada: o que tratar antes, quem assina e que impostos pagas» (26/12/2026), com o artigo 45.º do Código do IRS. Exemplo calculado por nós.", [
    "Vendeste uma casa herdada? Esta é a conta da mais-valia.",
    "O valor de aquisição é o que consta do Imposto do Selo, não o que o falecido pagou.",
    "Exemplo: venda por 210 000 €, valor no Selo de 120 000 € e 6 000 € de despesas.",
    "Ganho de 84 000 €. Entre três irmãos, 28 000 € a cada um.",
    "O imposto depende do IRS de cada herdeiro. Simula com os teus números."],
    ["maisvalias", "heranças", "IRS", "imobiliário", "infoimobiliária"], True,
    "Casa herdada: a conta da mais-valia entre três irmãos")

D["20270106i"] = I("Dado", "O DADO · OBRAS", "Fonte: Info Imobiliária (23/12/2026), com o Decreto-Lei n.º 108/2026.", [
    ("h", "Coima por obras sem o título exigido", 74), ("pair", ("MÍNIMO", "500 €"), ("MÁXIMO", "200 000 €")),
    ("pn", "Para pessoa singular. A câmara pode ainda ordenar o embargo e, em último caso, a demolição.", 40), ("p", "Quanto mais cedo falares com um técnico, mais opções tens.", 36)])
add("20270106i", "17:10", "imagem", "Obras sem o título exigido: coima de 500 € a 200 000 €", "Info Imobiliária, «Obras em casa sem licença: o que podes fazer e o que arriscas» (23/12/2026), com o Decreto-Lei n.º 108/2026.", [
    "Obras sem o título que era exigido: coima de 500 € a 200 000 € para pessoa singular.",
    "A câmara pode também ordenar o embargo, trabalhos de correção e, em último caso, a demolição.",
    "Se for possível cumprir as regras, a câmara notifica para legalizar.",
    "Quanto mais cedo falares com um técnico, mais opções tens."],
    ["obras", "licença", "legalização", "imobiliário", "infoimobiliária"], True)

D["20270106v3"] = V("Erro comum", "ERRO COMUM · COMPRAR", "Fonte: Info Imobiliária (25/12/2026), com a DECO PROteste.", [
    [("h", "Dispensar a declaração de dívidas", 84)],
    [("card", "O ERRO", "Prescindir da declaração do condomínio na escritura para despachar.")],
    [("card", "O RISCO", "Passas a ser responsável por qualquer dívida do vendedor ao condomínio.")],
    [("card", "FAZ ASSIM", "Pede a declaração ao administrador. Tem 10 dias para a emitir.")],
    [("pn", "Vê também as atas e o valor do fundo de reserva.", 48)],
], ("Não dispenses este documento.", "Documentos para vender casa"))
add("20270106v3", "20:30", "video", "Erro comum: dispensar a declaração de dívidas do condomínio",
    "Info Imobiliária, «Quota de condomínio: como se calcula e o que é o fundo de reserva» (25/12/2026), com a DECO PROteste.", [
    "Erro comum: dispensar a declaração de dívidas do condomínio.",
    "Se prescindires dela na escritura, assumes a responsabilidade por qualquer dívida do vendedor.",
    "Pede a declaração ao administrador: tem 10 dias para a emitir.",
    "Confirma também as atas e se há obras aprovadas por pagar.",
    "Pergunta quanto tem o fundo de reserva."],
    ["condomínio", "comprarcasa", "escritura", "errocomum", "infoimobiliária"], True,
    "Erro comum: dispensar a declaração de dívidas do condomínio")

# ================= QUI 7/1 =================
D["20270107v1"] = V("Checklist", "CHECKLIST · OBRAS", "Fonte: Info Imobiliária (23/12/2026), com o Decreto-Lei n.º 108/2026.", [
    [("h", "Obra isenta: o que falta fazer", 84)],
    [("chk", "Descreve a obra com medidas: área, altura e distância à rua.")],
    [("chk", "Compara com os limites e com o regulamento da câmara.")],
    [("chk", "Informa a câmara até cinco dias antes de começar.")],
    [("chk", "Afixa o aviso no local e guarda o comprovativo.")],
], ("Isenta não é sem regras.", "Lê o artigo no site"))
add("20270107v1", "10:00", "video", "Obra isenta de licença: o aviso à câmara cinco dias antes",
    "Info Imobiliária, «Obras em casa sem licença: o que podes fazer e o que arriscas» (23/12/2026), com o Decreto-Lei n.º 108/2026.", [
    "Obra isenta de licença? Ainda tens de avisar a câmara.",
    "Descreve a obra por escrito, com área, altura e distância à rua.",
    "Compara com os limites nacionais e com o regulamento da tua câmara.",
    "Informa a câmara até cinco dias antes de começar e afixa o aviso no local.",
    "As obras de conservação só no interior ficam dispensadas deste aviso."],
    ["obras", "licença", "câmaramunicipal", "casaevida", "infoimobiliária"], True,
    "Obra isenta de licença: avisa a câmara cinco dias antes")

D["20270107c"] = C("Guia", "GUIA · VENDER", "VENDER SEM AGENTE", "Fonte: Info Imobiliária (27/12/2026), com a CGD. Informação geral.", [
    [("h", "O que passas a fazer tu", 84), ("p", "Se vendes sem agente.", 46)],
    [("card", "O PREÇO", "Comparar anúncios e vendas na zona, ver o VPT e fixar o mínimo que aceitas.")],
    [("card", "A DIVULGAÇÃO", "Fotografias cuidadas, portais e redes sociais. Conta com pagar publicidade.")],
    [("card", "AS VISITAS", "Faz-te acompanhar por alguém e não aceites a primeira proposta só por ser a primeira.")],
    END("Pede a revisão do CPCV a um advogado."),
])
add("20270107c", "12:30", "carrossel", "Vender sem agente: o que passas a fazer", "Info Imobiliária, «Vender casa sem agente imobiliário: compensa mesmo?» (27/12/2026), com a CGD.", [
    "Vender sem agente: o que passas a fazer tu.",
    "O preço: compara anúncios e vendas na zona, vê o VPT e fixa o mínimo que aceitas.",
    "A divulgação: fotografias cuidadas, portais e redes sociais. Conta com pagar publicidade.",
    "As visitas: faz-te acompanhar por alguém e não aceites a primeira proposta só por ser a primeira.",
    "Pede a revisão do contrato-promessa a um advogado ou solicitador."],
    ["vendercasa", "semagente", "dicasdevenda", "imobiliário", "infoimobiliária"], True)

D["20270107v2"] = V("Conta", "A CONTA DA SEMANA · IMPOSTOS", "Fonte: Info Imobiliária (24/12/2026). Exemplo calculado por nós, com VPT e taxas escolhidos por nós.", [
    [("h", "IMI Familiar: a conta", 84), ("p", "IMI = VPT × taxa − dedução fixa.", 44)],
    [("card", "1 DEPENDENTE", "VPT de 100 000 € a 0,30%: 300 € − 30 € = 270 €.")],
    [("card", "2 DEPENDENTES", "VPT de 150 000 € a 0,30%: 450 € − 70 € = 380 €.")],
    [("card", "3 DEPENDENTES", "VPT de 120 000 € a 0,35%: 420 € − 140 € = 280 €.")],
    [("pn", "No terceiro caso, o desconto é um terço do imposto.", 46)],
], ("Vê o teu VPT na caderneta.", "Tabela do IMI 2026"))
add("20270107v2", "14:30", "video", "IMI Familiar: três casas, três descontos",
    "Info Imobiliária, «IMI Familiar: quanto desconto tens por filho e como saber se o teu município aplica» (24/12/2026). Exemplo calculado por nós.", [
    "IMI Familiar: a conta com três exemplos.",
    "IMI = VPT × taxa − dedução fixa.",
    "Um dependente, VPT de 100 000 € a 0,30%: 300 € menos 30 € dão 270 €.",
    "Dois dependentes, VPT de 150 000 € a 0,30%: 450 € menos 70 € dão 380 €.",
    "Três dependentes, VPT de 120 000 € a 0,35%: 420 € menos 140 € dão 280 €."],
    ["IMI", "IMIFamiliar", "VPT", "imobiliário", "infoimobiliária"], True,
    "IMI Familiar: a conta com três exemplos de VPT e taxa")

D["20270107i"] = I("Dado", "O DADO · VENDER", "Fonte: gov.pt, via Info Imobiliária (26/12/2026). Confirma o preço atual no balcão.", [
    ("h", "Habilitação de herdeiros", 76), ("pair", ("COM REGISTO", "375 €"), ("COM PARTILHA", "425 €")),
    ("pn", "Mais 50 € se os herdeiros forem casados entre si, e custos adicionais por cada bem a registar.", 40), ("p", "O gov.pt recomenda começar até ao fim do terceiro mês depois da morte.", 36)])
add("20270107i", "16:10", "imagem", "Habilitação de herdeiros: 375 € com registo e 425 € com partilha", "Info Imobiliária, «Vender casa herdada» (26/12/2026), com o gov.pt (Habilitação de herdeiros com registo e partilha dos bens).", [
    "Habilitação de herdeiros, segundo o gov.pt: 375 € com registo e 425 € com partilha e registo.",
    "Mais 50 € se os herdeiros forem casados entre si, e custos adicionais por cada bem a registar.",
    "O pedido não é obrigatório, mas o gov.pt recomenda começar até ao fim do terceiro mês depois da morte.",
    "Confirma sempre o preço atual no balcão."],
    ["heranças", "herdeiros", "vendercasa", "imobiliário", "infoimobiliária"], True)

D["20270107v3"] = V("Checklist", "CHECKLIST · VENDER", "Fonte: Info Imobiliária (22/12/2026), com o Decreto-Lei n.º 101-D/2020.", [
    [("h", "Certificado energético: quando não é exigido", 72)],
    [("chk", "Doação, legado ou herança.")],
    [("chk", "Arrendamento da tua residência por menos de quatro meses.")],
    [("chk", "Novo contrato com quem já era o inquilino.")],
    [("pn", "Se o teu caso não é igual a estes, parte do princípio de que é obrigatório.", 44)],
], ("Na dúvida, confirma.", "Lê o artigo no site"))
add("20270107v3", "19:20", "video", "Certificado energético: quando não é exigido",
    "Info Imobiliária, «Certificado energético: quando é obrigatório, quanto custa e quanto dura» (22/12/2026), com o Decreto-Lei n.º 101-D/2020.", [
    "Certificado energético: quando não é exigido?",
    "Na doação, no legado ou na herança.",
    "No arrendamento da residência habitual do senhorio por menos de quatro meses.",
    "Num novo contrato com quem já era o inquilino.",
    "Se o teu caso não é igual a estes, parte do princípio de que é obrigatório."],
    ["certificadoenergético", "vendercasa", "arrendar", "imobiliário", "infoimobiliária"], True,
    "Certificado energético: os casos em que não é exigido")

# ================= SEX 8/1 =================
D["20270108v1"] = V("Conta", "A CONTA DA SEMANA · CONDOMÍNIO", "Fonte: Info Imobiliária (25/12/2026), com a Portaria n.º 480-A/2025/1 (IAS 2026: 537,13 €). Exemplo calculado por nós.", [
    [("h", "Quotas em atraso: quando avança a cobrança?", 70), ("p", "Quota de 93,50 € por mês.", 46)],
    [("card", "A REGRA", "O administrador deve propor a ação em 90 dias, se a dívida for igual ou superior ao IAS.")],
    [("card", "O IAS EM 2026", "537,13 €.")],
    [("card", "CINCO MESES", "467,50 €: abaixo do IAS.")],
    [("num", "561,00 €", 130), ("p", "ao sexto mês: já ultrapassa o IAS.", 44)],
], ("Paga as quotas a tempo.", "Lê o artigo no site"))
add("20270108v1", "09:40", "video", "Quotas de condomínio: 561 € ao sexto mês ultrapassam o IAS de 537,13 €",
    "Info Imobiliária, «Quota de condomínio: como se calcula e o que é o fundo de reserva» (25/12/2026), com a Portaria n.º 480-A/2025/1. Exemplo calculado por nós.", [
    "Quotas de condomínio em atraso: quando avança a cobrança?",
    "O administrador deve propor a ação em 90 dias, se a dívida for igual ou superior ao IAS do ano.",
    "Em 2026, o IAS é de 537,13 €.",
    "Com uma quota de 93,50 €: cinco meses são 467,50 €, abaixo do IAS.",
    "Ao sexto mês são 561 €, e a dívida ultrapassa o IAS."],
    ["condomínio", "quotasematraso", "IAS", "imobiliário", "infoimobiliária"], True,
    "Quotas de condomínio em atraso: quando avança a cobrança")

D["20270108c"] = C("Guia", "GUIA · VENDER", "CERTIFICADO ENERGÉTICO", "Fonte: Info Imobiliária (22/12/2026), com a ADENE e o Decreto-Lei n.º 101-D/2020. Informação geral.", [
    [("h", "Certificado energético: o essencial", 80), ("p", "Quatro números e uma regra.", 46)],
    [("card", "QUANDO", "É obrigatório na venda e no arrendamento, e a classe tem de constar do anúncio.")],
    [("card", "VALIDADE", "10 anos numa casa de habitação.")],
    [("card", "CUSTO", "Registo de 28 € a 65 €, mais IVA, e os honorários do perito.")],
    END("Coima de 250 € a 3 740 € a particulares."),
])
add("20270108c", "11:50", "carrossel", "Certificado energético: o essencial", "Info Imobiliária, «Certificado energético: quando é obrigatório, quanto custa e quanto dura» (22/12/2026), com a ADENE e o Decreto-Lei n.º 101-D/2020.", [
    "Certificado energético: o essencial.",
    "É obrigatório na venda e no arrendamento, e a classe energética tem de constar do anúncio.",
    "Vale 10 anos numa casa de habitação.",
    "O registo custa de 28 € a 65 €, mais IVA, e somam-se os honorários do perito.",
    "Quem falha arrisca coimas de 250 € a 3 740 €, se for pessoa singular."],
    ["certificadoenergético", "vendercasa", "arrendar", "imobiliário", "infoimobiliária"], True)

D["20270108v2"] = V("Pergunta", "PERGUNTA DA SEMANA · VENDER", "Fonte: Info Imobiliária (26/12/2026), com o Código Civil. Informação geral.", [
    [("h", "Herança por partilhar: quem assina a venda?", 74)],
    [("card", "A REGRA", "Os direitos da herança exercem-se em conjunto por todos os herdeiros.")],
    [("card", "NA PRÁTICA", "Basta um não assinar para a venda parar.")],
    [("card", "A ESCRITURA", "Pode ser assinada com os herdeiros presentes ou representados por procuração.")],
    [("pn", "Com a partilha feita, vende quem ficou com a casa.", 46)],
], ("Combina tudo antes de anunciar.", "Lê o artigo no site"))
add("20270108v2", "14:10", "video", "Herança por partilhar: todos os herdeiros têm de assinar a venda",
    "Info Imobiliária, «Vender casa herdada: o que tratar antes, quem assina e que impostos pagas» (26/12/2026), com o Código Civil.", [
    "Herança por partilhar: quem assina a venda da casa?",
    "Todos os herdeiros, em conjunto.",
    "Na prática, basta um não assinar para a venda parar.",
    "Podem estar presentes ou representados por procuração.",
    "Com a partilha feita e a casa atribuída a um herdeiro, vende esse herdeiro, sozinho."],
    ["heranças", "herdeiros", "vendercasa", "imobiliário", "infoimobiliária"], True,
    "Herança por partilhar: quem tem de assinar a venda da casa")

D["20270108i"] = I("Dado", "O DADO · IMPOSTOS", "Fonte: Info Imobiliária (24/12/2026), com o Código do IMI.", [
    ("h", "IMI Familiar: que agregado conta?", 76), ("num", "31 dez", 130),
    ("pn", "O agregado do último dia do ano anterior àquele a que o imposto respeita.", 42), ("p", "O IMI de 2026, pago em 2027, usa o agregado de 31/12/2025.", 38)])
add("20270108i", "16:50", "imagem", "IMI Familiar: conta o agregado de 31 de dezembro do ano anterior", "Info Imobiliária, «IMI Familiar: quanto desconto tens por filho e como saber se o teu município aplica» (24/12/2026), com o Código do IMI.", [
    "IMI Familiar: que agregado conta?",
    "O que existia no último dia do ano anterior àquele a que o imposto respeita.",
    "O IMI de 2026, pago em 2027, usa o agregado de 31 de dezembro de 2025.",
    "Um filho que nasça em 2026 só conta no imposto seguinte."],
    ["IMI", "IMIFamiliar", "impostos", "imobiliário", "infoimobiliária"], True)

D["20270108v3"] = V("Pergunta", "PERGUNTA DA SEMANA · OBRAS", "Fonte: Info Imobiliária (23/12/2026), com o Decreto-Lei n.º 108/2026. Informação geral.", [
    [("h", "Posso fechar a varanda sem licença?", 84)],
    [("card", "A RESPOSTA", "Não está entre as obras isentas.")],
    [("card", "PORQUÊ", "É uma alteração exterior: exige comunicação prévia ou licença, conforme o caso.")],
    [("card", "NO PRÉDIO", "Pode precisar também da autorização do condomínio.")],
    [("pn", "Fala com a câmara antes de encomendares a obra.", 48)],
], ("Pergunta primeiro.", "Lê o artigo no site"))
add("20270108v3", "20:00", "video", "Fechar a varanda: não está entre as obras isentas",
    "Info Imobiliária, «Obras em casa sem licença: o que podes fazer e o que arriscas» (23/12/2026), com o Decreto-Lei n.º 108/2026.", [
    "Posso fechar a varanda sem licença?",
    "Não está entre as obras isentas.",
    "É uma alteração exterior, que exige comunicação prévia ou licença, conforme o caso.",
    "Num prédio, pode precisar também da autorização do condomínio.",
    "Fala com a câmara antes de encomendares a obra."],
    ["obras", "varanda", "licença", "casaevida", "infoimobiliária"], True,
    "Fechar a varanda sem licença: o que diz a lei das obras")

# ================= SÁB 9/1 =================
D["20270109v1"] = V("Conta", "A CONTA DA SEMANA · VENDER", "Fonte: CGD, via Info Imobiliária (27/12/2026). Valores de referência de 2022 e 2023: confirma os atuais.", [
    [("h", "Custos que passam a ser teus", 84), ("p", "Se vendes sem agente.", 46)],
    [("card", "CERTIDÃO PERMANENTE", "15 € online ou 20 € presencialmente.")],
    [("card", "CERTIFICADO ENERGÉTICO", "De 28 € (T0 e T1) a 65 € (T6 ou superior), mais IVA e os honorários do perito.")],
    [("card", "CANCELAR A HIPOTECA", "50 € na Conservatória, com o distrate do banco gratuito.")],
    [("pn", "A caderneta predial é gratuita no Portal das Finanças.", 46)],
], ("Confirma os valores atuais.", "Documentos para vender casa"))
add("20270109v1", "10:20", "video", "Vender sem agente: certidão, certificado e hipoteca custam isto",
    "Info Imobiliária, «Vender casa sem agente imobiliário: compensa mesmo?» (27/12/2026), com a CGD (valores de referência de 2022 e 2023).", [
    "Vender sem agente: custos de referência que passam a ser teus.",
    "Certidão permanente do registo predial: 15 € online ou 20 € presencialmente.",
    "Certificado energético: de 28 € a 65 €, mais IVA e os honorários do perito.",
    "Cancelar a hipoteca na Conservatória: 50 €, com o distrate do banco gratuito.",
    "São valores da CGD de 2022 e 2023. Confirma os atuais."],
    ["vendercasa", "documentos", "custos", "imobiliário", "infoimobiliária"], True,
    "Vender sem agente: os custos de referência da papelada")

D["20270109c"] = C("Guia", "GUIA · CONDOMÍNIO", "QUOTA DE CONDOMÍNIO", "Fonte: Info Imobiliária (25/12/2026), com a Lei n.º 8/2022. Informação geral.", [
    [("h", "Como se calcula a quota de condomínio", 74), ("p", "Em quatro ideias.", 46)],
    [("card", "O ORÇAMENTO", "A assembleia aprova todos os anos as despesas comuns.")],
    [("card", "A PERMILAGEM", "As despesas dividem-se pelo valor de cada fração. O dobro da permilagem paga o dobro.")],
    [("card", "AS EXCEÇÕES", "Nos elevadores só pagam as frações que eles servem.")],
    END("Pede o título constitutivo antes da escritura."),
])
add("20270109c", "12:20", "carrossel", "Quota de condomínio: orçamento, permilagem e exceções", "Info Imobiliária, «Quota de condomínio: como se calcula e o que é o fundo de reserva» (25/12/2026).", [
    "Como se calcula a quota de condomínio.",
    "Todos os anos, a assembleia de condóminos aprova o orçamento das despesas comuns.",
    "Em regra, dividem-se pela permilagem de cada fração. O dobro da permilagem paga o dobro.",
    "Nos elevadores só pagam as frações que eles servem.",
    "A permilagem está no título constitutivo. Pede-o antes da escritura."],
    ["condomínio", "quotas", "permilagem", "imobiliário", "infoimobiliária"], True)

D["20270109v2"] = V("Pergunta", "PERGUNTA DA SEMANA · VENDER", "Fonte: Info Imobiliária (26/12/2026), com a CGD. Informação geral.", [
    [("h", "Um herdeiro vende só a sua quota", 76)],
    [("card", "O AVISO", "Carta registada com aviso de receção aos outros comproprietários.")],
    [("card", "O PRAZO", "8 dias, salvo acordo diferente, para exercerem a preferência.")],
    [("card", "SE NÃO AVISARES", "O comproprietário esquecido pode ir a tribunal, em regra em 6 meses.")],
    [("pn", "Se todos vendem o imóvel em conjunto, não há preferência.", 46)],
], ("Avisa por escrito.", "Lê o artigo no site"))
add("20270109v2", "13:50", "video", "Vender só a tua quota: 8 dias de preferência aos outros herdeiros",
    "Info Imobiliária, «Vender casa herdada: o que tratar antes, quem assina e que impostos pagas» (26/12/2026), com a CGD (Direito de preferência).", [
    "Vais vender só a tua quota de uma casa herdada?",
    "Avisa os outros comproprietários por carta registada com aviso de receção.",
    "Eles têm 8 dias, salvo acordo diferente, para exercerem a preferência.",
    "Sem aviso, o comproprietário esquecido pode ir a tribunal, em regra em 6 meses.",
    "Se todos vendem o imóvel em conjunto, não há preferência."],
    ["heranças", "preferência", "vendercasa", "imobiliário", "infoimobiliária"], True,
    "Vender a tua quota de uma casa herdada: o direito de preferência")

D["20270109i"] = I("Dado", "O DADO · OBRAS", "Fonte: Info Imobiliária (23/12/2026), com o Decreto-Lei n.º 108/2026.", [
    ("h", "Pintar ou arranjar o telhado", 76), ("pn", "São obras de conservação: isentas de licença e de comunicação prévia.", 44),
    ("pn", "Se forem só no interior, ficam também dispensadas do aviso à câmara.", 42), ("p", "Em imóveis classificados e zonas de proteção, confirma sempre.", 38)])
add("20270109i", "16:00", "imagem", "Pintar ou arranjar o telhado: obras de conservação isentas", "Info Imobiliária, «Obras em casa sem licença: o que podes fazer e o que arriscas» (23/12/2026), com o Decreto-Lei n.º 108/2026.", [
    "Pintar a casa ou arranjar o telhado precisa de licença? Não.",
    "São obras de conservação, isentas de licença e de comunicação prévia.",
    "Se forem só no interior, ficam também dispensadas do aviso à câmara.",
    "Em imóveis classificados e zonas de proteção, confirma sempre."],
    ["obras", "conservação", "casaevida", "imobiliário", "infoimobiliária"], True)

D["20270109v3"] = V("A ou B", "A OU B · VENDER", "Fonte: Info Imobiliária (27/12/2026). A posição é da equipa. Informação geral.", [
    [("h", "Vender sem agente: quando compensa?", 76)],
    [("card", "COMPENSA", "Documentação em ordem, zona com procura, preço fundamentado e tempo para as visitas.")],
    [("card", "NÃO COMPENSA", "Hipoteca por cancelar, licença de utilização em falta, herança com vários proprietários ou dívidas ao condomínio.")],
    [("card", "MEIO-TERMO", "Um contrato de mediação sem exclusividade.")],
    [("pn", "Na nossa opinião, a documentação decide.", 48)],
], ("Começa pelos documentos.", "Documentos para vender casa"))
add("20270109v3", "19:50", "video", "Vender sem agente: quando compensa e quando não",
    "Info Imobiliária, «Vender casa sem agente imobiliário: compensa mesmo?» (27/12/2026). Posição da equipa.", [
    "Vender sem agente: quando compensa?",
    "Na nossa opinião, compensa com documentação em ordem, zona com procura, preço fundamentado e tempo para as visitas.",
    "Não compensa com hipoteca por cancelar, licença de utilização em falta ou dívidas ao condomínio.",
    "Nem numa herança com vários proprietários.",
    "Um meio-termo é um contrato de mediação sem exclusividade."],
    ["vendercasa", "semagente", "mediaçãoimobiliária", "imobiliário", "infoimobiliária"], True,
    "Vender sem agente: quando compensa e quando é melhor ter agência")

# ================= DOM 10/1 =================
D["20270110v1"] = V("Notícia", "O QUE MUDOU · COMPRAR", "Fonte: Info Imobiliária (11/11/2026), com o Decreto-Lei n.º 108/2026, via ComparaJá.", [
    [("h", "Escritura: o que mudou em outubro", 80), ("p", "Em vigor desde 1 de outubro de 2026.", 46)],
    [("card", "A REGRA", "A escritura de venda de um edifício tem de dizer se há título urbanístico.")],
    [("card", "O RISCO", "Sem essa menção, segundo a ComparaJá, o negócio pode ser anulado.")],
    [("card", "ATENÇÃO", "Não ter título não torna a casa ilegal, mas tem de ficar registado.")],
    [("pn", "Pede o título ao vendedor logo no início.", 50)],
], ("Antes de ir ao notário.", "Lê o artigo no site"))
add("20270110v1", "09:50", "video", "Escritura: tem de constar se a casa tem título urbanístico",
    "Info Imobiliária, «Escritura: desde 1 de outubro tem de constar se a casa tem título urbanístico» (11/11/2026), com o Decreto-Lei n.º 108/2026, via ComparaJá.", [
    "Escritura: o que mudou desde 1 de outubro de 2026.",
    "A escritura de venda de um edifício tem de dizer se há título urbanístico.",
    "Sem essa menção, segundo a ComparaJá, o negócio pode ser anulado.",
    "Não ter título não torna a casa ilegal, mas tem de ficar registado.",
    "Pede o título ou a licença ao vendedor logo no início."],
    ["escritura", "comprarcasa", "vendercasa", "imobiliário", "infoimobiliária"], True,
    "Escritura: tem de constar se a casa tem título urbanístico")

D["20270110c"] = C("Passo a passo", "PASSO A PASSO · OBRAS", "ANTES DE COMEÇAR A OBRA", "Fonte: Info Imobiliária (23/12/2026), com o Decreto-Lei n.º 108/2026. Informação geral.", [
    [("h", "Antes de começar uma obra", 84), ("p", "Quatro passos.", 46)],
    [("card", "1. MEDE", "Descreve a obra por escrito: área, altura e distância à via pública.")],
    [("card", "2. COMPARA", "Vê os limites da lei e o regulamento da tua câmara.")],
    [("card", "3. AVISA", "Informa a câmara até cinco dias antes e afixa o aviso no local.")],
    END("Fixa tudo no contrato com o empreiteiro."),
])
add("20270110c", "11:40", "carrossel", "Antes de começar uma obra: medir, comparar, avisar", "Info Imobiliária, «Obras em casa sem licença: o que podes fazer e o que arriscas» (23/12/2026), com o Decreto-Lei n.º 108/2026.", [
    "Antes de começar uma obra em casa: quatro passos.",
    "1. Descreve a obra por escrito: área, altura e distância à via pública.",
    "2. Compara com os limites da lei e com o regulamento da tua câmara.",
    "3. Informa a câmara até cinco dias antes e afixa o aviso no local.",
    "4. Fixa tudo no contrato de empreitada com o empreiteiro."],
    ["obras", "empreitada", "licença", "casaevida", "infoimobiliária"], True)

D["20270110v2"] = V("Passo a passo", "COMO FUNCIONA · HERANÇAS", "Fonte: Fieldfisher e Info Imobiliária (26/12/2026). Decreto-Lei n.º 233/2026. Exemplo calculado por nós.", [
    [("h", "Venda judicial de herança: como corre", 76)],
    [("card", "PRIMEIRO", "Em regra, a venda é por leilão eletrónico, com um preço-base fixado a partir de avaliações.")],
    [("card", "PARAR", "O processo pode ser suspenso seis meses para os herdeiros chegarem a acordo.")],
    [("card", "FICAR COM A CASA", "Os herdeiros podem adquiri-la por remição, pelo preço da venda.")],
    [("pn", "Exemplo: casa de 300 000 € e três herdeiros: 100 000 € a cada um.", 44)],
], ("Antes disso, tenta um acordo.", "Lê o artigo no site"))
add("20270110v2", "14:20", "video", "Venda judicial de uma herança: leilão, seis meses de pausa e remição",
    "Fieldfisher, «Heranças indivisas: novo regime facilita a venda judicial de imóveis», e Info Imobiliária, «Vender casa herdada» (26/12/2026). Decreto-Lei n.º 233/2026. Exemplo calculado por nós.", [
    "Venda judicial de uma herança: como corre?",
    "Em regra, por leilão eletrónico, com um preço-base fixado a partir de avaliações.",
    "O processo pode ser suspenso seis meses para os herdeiros chegarem a acordo.",
    "Os herdeiros podem ficar com o imóvel por remição, pelo preço da venda.",
    "Exemplo: casa vendida por 300 000 € e três herdeiros em partes iguais: 100 000 € a cada um, antes de custos e impostos."],
    ["heranças", "herdeiros", "leilão", "imobiliário", "infoimobiliária"], True,
    "Venda judicial de herança: leilão, seis meses de pausa e remição")

D["20270110i"] = I("Dado", "O DADO · COMPRAR", "Fonte: Info Imobiliária (11/11/2026), via ComparaJá.", [
    ("h", "Ficha técnica da habitação", 76), ("num", "1 jan 2024", 120),
    ("pn", "Desde esta data deixou de ter de ser apresentada na escritura.", 44), ("p", "Continua a existir e não prova, por si só, que a casa está regularizada.", 38)])
add("20270110i", "16:30", "imagem", "Ficha técnica da habitação: já não é exigida na escritura", "Info Imobiliária, «Escritura: desde 1 de outubro tem de constar se a casa tem título urbanístico» (11/11/2026), via ComparaJá.", [
    "Ficha técnica da habitação: desde 1 de janeiro de 2024 deixou de ter de ser apresentada na escritura.",
    "Continua a existir: o promotor tem de a preparar e guardar.",
    "Descreve a casa à data da construção e, por si só, não prova que o imóvel está regularizado junto da câmara."],
    ["escritura", "fichatécnica", "comprarcasa", "imobiliário", "infoimobiliária"], False)

D["20270110v3"] = V("Erro comum", "ERRO COMUM · IMPOSTOS", "Fonte: Info Imobiliária (26/12/2026), com o artigo 45.º do Código do IRS.", [
    [("h", "Casa herdada: o valor errado na mais-valia", 76)],
    [("card", "O ERRO", "Usar como valor de compra o que o falecido pagou pela casa.")],
    [("card", "A REGRA", "O valor de aquisição é o da liquidação do Imposto do Selo, ou o que serviria de base.")],
    [("card", "A DATA", "A data de aquisição é a da abertura da herança, ou seja, a do óbito.")],
    [("pn", "Guarda a participação do Imposto do Selo.", 50)],
], ("Confirma com um contabilista.", "Calculadora de mais-valias"))
add("20270110v3", "20:15", "video", "Erro comum: usar o preço que o falecido pagou na mais-valia da casa herdada",
    "Info Imobiliária, «Vender casa herdada: o que tratar antes, quem assina e que impostos pagas» (26/12/2026), com o artigo 45.º do Código do IRS.", [
    "Erro comum: usar o preço que o falecido pagou como valor de compra.",
    "Na casa herdada, o valor de aquisição é o da liquidação do Imposto do Selo.",
    "A data de aquisição é a da abertura da herança, ou seja, a do óbito.",
    "Guarda a participação do Imposto do Selo: tem o valor que serve de base.",
    "Simula a mais-valia na calculadora do site."],
    ["maisvalias", "heranças", "IRS", "errocomum", "infoimobiliária"], True,
    "Erro comum: o valor de compra na mais-valia de uma casa herdada")

verifica(P)
