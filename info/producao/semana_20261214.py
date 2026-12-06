# Info Imobiliária - 14 a 20/12/2026. Factos lidos nos artigos publicados do site a 6/12/2026; contas verificadas abaixo.
from modelos import V, C, I, END

pm = lambda P, t, n=360: (lambda r: P * r / (1 - (1 + r) ** -n))(t / 12)
fm = lambda v: f"{v:,.2f}".replace(",", " ").replace(".", ",")
# juros: 3,12% menos 0,31 pontos = 2,81%
assert round(3.12 - 0.31, 2) == 2.81
assert fm(pm(150000, .0281)) == "617,14" and fm(pm(150000, .0312)) == "642,16"
assert fm(pm(150000, .0312) - pm(150000, .0281)) == "25,02" and round((pm(150000, .0312) - pm(150000, .0281)) * 12) == 300
assert round(3.14 - 3.08, 2) == 0.06
# avaliação bancária
assert 80 * 2282 == 182560 and 0.9 * 182560 == 164304 and 200000 - 164304 == 35696 and 35696 - 20000 == 15696 and 200000 - 180000 == 20000
# INE
assert 1297 * 80 == 103760 and 2076 * 80 == 166080 and 166080 - 103760 == 62320
assert round(6.31 * 80, 2) == 504.80 and round(9.29 * 80, 2) == 743.20 and round(743.20 - 504.80, 2) == 238.40
assert round(9.29 / 6.31 * 100 - 100, 2) == 47.23 and 2764.98 / 2051.28 > 1.34 and 2764.98 / 2051.28 < 1.36
# obras arrendada
assert 1200 + 1200 * .05 == 1260 and round(1260 / 750, 2) == 1.68 and 1260 - 750 == 510 and 750 - 510 == 240
# empreitada
assert 200000 * .10 == 20000 and 24000 * .2 == 4800 and 24000 * .4 == 9600 and 24000 * .3 == 7200 and 24000 * .1 == 2400
assert 4800 + 9600 == 14400 and 14400 + 7200 == 21600 and 21600 + 2400 == 24000
# distrate
assert 140000 * .005 == 700 and 140000 * .02 == 2800 and 250000 - 140000 - 700 == 109300 and 250000 - 140000 - 2800 == 107200
# leilão
assert 200000 * .5 == 100000 and 200000 * .85 == 170000 and 170000 * 1.01 == 171700
assert 150000 * .008 == 1200 and 105000 * .008 == 840 and 75000 * .008 == 600 and 150000 * .7 == 105000 and 150000 * .5 == 75000
# potência
assert 2000 + 1800 + 2000 + 150 + 100 == 6050 and round(6050 / .98) == 6173 and round(6050 / .98 / 1000, 2) == 6.17
assert 6050 - 2000 == 4050 and round(4050 / .98 / 1000, 2) == 4.13
# IMI
assert 25000 * .003 == 75 and 100000 * .0035 == 350 and round(140000 * .004) == 560

D = {}
# ================= DOM 14/12 =================
D["20261214v1"] = V("Notícia", "NOTÍCIA · CRÉDITO", "Fonte: Banco de Portugal, via ECO (2/12/2026).", [
    [("h", "Juros do crédito habitação: 3,12% em outubro", 74), ("p", "Sétima subida seguida.", 46)],
    [("card", "A TAXA MÉDIA", "3,12% nos novos empréstimos à habitação, mais 0,04 pontos percentuais do que em setembro.")],
    [("card", "A SÉRIE", "Sobe todos os meses desde abril: mais 0,31 pontos percentuais em sete meses. Já não se via este valor desde março de 2025.")],
    [("card", "ZONA EURO", "A média da zona euro foi de 3,69%. Portugal tem a quinta taxa mais baixa.")],
    [("pn", "É uma média de contratos novos, não a taxa do teu crédito. A tua prestação depende do indexante e do spread.", 44)],
], ("Pede propostas e compara.", "Calculadora de crédito habitação"))
D["20261214v2"] = V("Guia", "GUIA · COMPRAR", "Fonte: Info Imobiliária, «Comprar casa em leilão» (3/12/2026). Informação geral.", [
    [("h", "Casas em leilão: quem as vende?", 80), ("p", "Em regra, são imóveis penhorados.", 46)],
    [("card", "QUEM VENDE", "A entidade que cobra a dívida: as Finanças, a Segurança Social, um banco ou um processo de execução em tribunal.")],
    [("card", "NAS FINANÇAS", "O leilão eletrónico parte de 70% do VPT. Sem propostas, pode seguir carta fechada com base de 50% do VPT.")],
    [("card", "NOS BANCOS", "Não há leilão nem carta fechada: visita, proposta e compra como numa venda normal.")],
    [("pn", "O VPT é o valor que está na caderneta predial.", 50)],
], ("Só licitas com tudo visto.", "Calculadora de custos de aquisição"))
D["20261214v3"] = V("Pergunta", "PERGUNTA DA SEMANA · ARRENDAR", "Fonte: Info Imobiliária, «Obras em casa arrendada» (5/12/2026). Informação geral.", [
    [("h", "Obras em casa arrendada: quem paga?", 78)],
    [("card", "O SENHORIO", "Paga as obras de conservação da casa, ordinárias ou extraordinárias (artigo 1074.º do Código Civil).")],
    [("card", "TU", "Pagas os danos que causares. A casa devolve-se como a recebeste, salvo o desgaste normal.")],
    [("card", "AVISA POR ESCRITO", "Carta registada ou e-mail, com fotografias. Um telefonema não chega como prova.")],
    [("pn", "O contrato pode ter regras próprias. Relê-o antes de falares com o senhorio.", 46)],
], ("Guarda sempre as provas.", "Mais dicas no site"))
D["20261214c"] = C("Guia", "GUIA · OBRAS", "CONTRATO DE EMPREITADA", "Fonte: Info Imobiliária, «Contrato de empreitada», com a Lei n.º 41/2015 e a DECO PROteste. Informação geral.", [
    [("h", "Contrato de empreitada: o que tem de ter", 70), ("p", "Obras particulares em casa.", 46)],
    [("card", "ACIMA DE 20 000 €", "É o limite a partir do qual o contrato tem de ser escrito: 10% de 200 000 €. Abaixo, escreve na mesma.")],
    [("card", "OS 5 ELEMENTOS MÍNIMOS", "Partes, alvará ou certificado da empresa, objeto da obra, valor e prazo de execução.")],
    [("card", "VALE A PENA JUNTAR", "Materiais, pagamentos por fases e a regra de que qualquer trabalho a mais se autoriza por escrito.")],
    END("Confirma o alvará no site do IMPIC."),
])
D["20261214i"] = I("Dado", "O DADO · IMPOSTOS", "Fonte: Código do IMI, art. 120.º, via Info Imobiliária.", [
    ("h", "Nota de IMI de exatamente 500 €", 76), ("num", "2 prestações", 110),
    ("pn", "Maio e novembro. Só acima de 500 € há três prestações.", 44), ("p", "Até 100 € paga-se tudo em maio. A data que manda é a da tua nota de cobrança.", 38)])
# ================= SEG 15/12 =================
D["20261215v1"] = V("Glossário", "GLOSSÁRIO · PROCESSO", "Fonte: Info Imobiliária, «Licença AMI» (30/11/2026). Informação geral.", [
    [("h", "Licença AMI", 100), ("p", "A licença das imobiliárias.", 46)],
    [("card", "O QUE É", "Licença que o IMPIC concede às empresas de mediação imobiliária. Sem ela, a empresa não pode exercer a atividade.")],
    [("card", "É DA EMPRESA", "A lei de 2013 não prevê licença individual para cada agente. Quem responde perante ti é a imobiliária.")],
    [("card", "COMO CONFIRMAR", "Pesquisa gratuita no site do IMPIC, por nome, número de licença ou NIF. O resultado é imediato.")],
    [("card", "ONDE APARECE", "O número da licença tem de constar nos contratos, nos anúncios e na correspondência.")],
], ("Confirma antes de assinares.", "Como vender casa, passo a passo"))
D["20261215v2"] = V("Glossário", "GLOSSÁRIO · CASA E VIDA", "Fonte: Info Imobiliária, «Potência contratada» (4/12/2026), com a ERSE.", [
    [("h", "Potência contratada", 92), ("p", "O limite de aparelhos ligados ao mesmo tempo.", 44)],
    [("card", "COMO SE PAGA", "Um valor fixo por dia, mesmo que não gastes um único kWh.")],
    [("card", "OS ESCALÕES", "Em casas há 13, de 1,15 a 41,4 kVA. Os mais contratados são os de 3,45 e 6,9 kVA.")],
    [("card", "O QUADRO DISPARA?", "Se dispara várias vezes por semana, estás curto. Se nunca dispara, podes estar a pagar folga a mais.")],
], ("Confirma o escalão na fatura.", "Mais dicas no site"))
D["20261215v3"] = V("Passo a passo", "PASSO A PASSO · VENDER", "Fonte: Info Imobiliária, «Vender casa com crédito por pagar» (2/12/2026). Informação geral.", [
    [("h", "Vender casa com crédito por pagar", 76)],
    [("card", "1. PEDE O VALOR EM DÍVIDA", "Por escrito, com a comissão de reembolso incluída, antes de fixares o preço de venda.")],
    [("card", "2. AVISA O BANCO", "O pré-aviso para o reembolso total é de 10 dias úteis.")],
    [("card", "3. PEDE O DISTRATE", "Pelo menos 10 dias antes da escritura. É o documento que prova que a dívida acabou.")],
    [("card", "4. NA ESCRITURA", "O banco confirma o pagamento e entrega o distrate. A emissão é gratuita.")],
], ("Vende com tudo em ordem.", "Como vender casa, passo a passo"))
D["20261215c"] = C("Guia", "GUIA · MERCADO", "CASAS E RENDAS: ESTUDO DO INE", "Fonte: INE, via ECO (3/12/2026). Medianas por metro quadrado, não o preço de uma casa concreta.", [
    [("h", "Casas e rendas: 3 números do estudo do INE", 70), ("p", "Divulgado a 3 de dezembro de 2026.", 44)],
    [("card", "ZONAS MUITO POVOADAS", "2 797 €/m² em 2025, cerca de três vezes o valor das zonas pouco povoadas (938 €/m²). A subida foi de 68,08%, contra cerca de 38%.")],
    [("card", "CIDADES", "Entre 16 cidades, Setúbal lidera com mais 78,29%, seguida do Funchal e de Sintra. A renda mais alta é a de Lisboa: 14,62 €/m².")],
    [("card", "NÃO RESIDENTES", "Pagaram em 2025 uma mediana de 2 764,98 €/m², contra 2 051,28 € dos residentes: cerca de 35% mais.")],
    END("Faz as contas ao teu caso."),
])
D["20261215i"] = I("Dado", "O DADO · COMPRAR", "Fonte: Info Imobiliária, «Comprar casa em leilão» (3/12/2026), com Santander e CGD.", [
    ("h", "Ganhaste o leilão. Quanto tempo tens para pagar?", 68), ("num", "15 dias", 130),
    ("pn", "Nos processos executivos, depois da notificação para depositar o preço.", 44), ("p", "Precisar de crédito não suspende o prazo. Fala com o banco antes de licitar.", 38)])
# ================= TER 16/12 =================
D["20261216v1"] = V("Notícia", "NOTÍCIA · MERCADO", "Fonte: INE, 25/11/2026. O dado de novembro sai a 29 de dezembro.", [
    [("h", "Avaliação bancária: 2 282 €/m² em outubro", 74), ("p", "Novo máximo, mas o ritmo abrandou.", 46)],
    [("card", "O DADO", "Mediana nacional de 2 282 €/m², mais 4 € do que em setembro.")],
    [("card", "FACE A UM ANO", "Subida de 12,7%, contra 14,2% em setembro.")],
    [("card", "PEDIDOS DE CRÉDITO", "Cerca de 31,4 mil avaliações, menos 7,4% do que em outubro de 2025.")],
    [("pn", "Não é o preço de venda nem o preço pedido. Se o banco avaliar abaixo do preço, é a avaliação que manda no crédito.", 44)],
], ("Conta com margem na entrada.", "Calculadora de custos de aquisição"))
D["20261216v2"] = V("Pergunta", "PERGUNTA DA SEMANA · IMPOSTOS", "Fonte: Código do IMI, art. 120.º, via Info Imobiliária, «Prazos de pagamento do IMI» (6/12/2026).", [
    [("h", "IMI: quantas prestações pagas?", 84)],
    [("card", "ATÉ 100 €", "Pagas tudo em maio.")],
    [("card", "ENTRE 100 € E 500 €", "Duas prestações: maio e novembro.")],
    [("card", "ACIMA DE 500 €", "Três prestações: maio, agosto e novembro.")],
    [("card", "CASAIS", "Na habitação própria e permanente, o escalão conta pelo total do imposto do casal.")],
    [("pn", "Podes sempre pagar tudo no prazo da primeira prestação.", 50)],
], ("Confirma a tua nota de cobrança.", "Tabela do IMI em 2026"))
D["20261216v3"] = V("Conta", "A CONTA DA SEMANA · OBRAS", "Exemplo calculado por nós. Fonte: Lei n.º 41/2015, via Info Imobiliária, «Contrato de empreitada».", [
    [("h", "Obra de 24 000 €: tens de ter contrato escrito?", 74), ("p", "O limite é de 20 000 €.", 46)],
    [("card", "A CONTA", "10% de 200 000 € (o limite da classe 1 dos alvarás) dá 20 000 €.")],
    [("card", "OBRA DE 24 000 €", "Passa o limite. O contrato tem de ser escrito, e a empresa guarda-o 10 anos.")],
    [("card", "OBRA DE 5 000 €", "A lei não obriga, mas escreve na mesma. Sem papel, só tens mensagens soltas para provar o combinado.")],
], ("Escreve tudo antes de começar.", "Mais dicas no site"))
D["20261216c"] = C("Guia", "GUIA · COMPRAR", "ANTES DE LICITAR", "Fonte: Info Imobiliária, «Comprar casa em leilão» (3/12/2026), com DECO PROteste, CGD e Santander. Informação geral.", [
    [("h", "Casa em leilão: o que verificar antes de licitar", 68), ("p", "Uma licitação não se retira.", 46)],
    [("card", "A CERTIDÃO DO REGISTO", "Mostra penhoras, hipotecas, usufrutos e litígios. Custa 15 € no Registo Predial Online e 20 € numa conservatória.")],
    [("card", "QUEM PODE FICAR COM A CASA", "Cônjuge, filhos e pais do proprietário têm direito de remição. Um inquilino com contrato de mais de dois anos tem preferência.")],
    [("card", "A CASA EM SI", "Visita sempre que possível. Vê se está ocupada, se tem licença de utilização e se é a totalidade ou só uma parte.")],
    END("Fixa um limite antes de licitar."),
])
D["20261216i"] = I("Dado", "O DADO · CASA E VIDA", "Fonte: ERSE (janeiro de 2026), via Info Imobiliária, «Potência contratada».", [
    ("h", "Baixar um escalão da potência contratada", 72), ("num", "20 a 30 €", 130),
    ("pn", "Poupança por ano, por cada escalão, até 6,9 kVA, segundo a ERSE.", 44), ("p", "Depende do contrato, do IVA e do ciclo horário. Quem tem tarifa social poupa menos.", 38)])
# ================= QUA 17/12 =================
D["20261217v1"] = V("Notícia", "NOTÍCIA · MERCADO", "Fonte: INE, via ECO (3/12/2026). Compara 2021 com 2025.", [
    [("h", "Casas 60% mais caras desde 2021", 82), ("p", "As rendas subiram menos.", 46)],
    [("card", "PREÇO DE VENDA", "Mediana de 1 297 €/m² em 2021 para 2 076 €/m² em 2025: mais 60,05%.")],
    [("card", "RENDAS", "Novos contratos: de 6,31 para 9,29 €/m². Mais 47,23%.")],
    [("card", "NOVOS CONTRATOS", "O número de novos contratos de arrendamento subiu 10,11% no período.")],
    [("pn", "São medianas nacionais, não o preço da tua casa. Depende da zona, da área e do estado do imóvel.", 44)],
], ("Compara arrendar com comprar.", "Calculadora arrendar ou comprar"))
D["20261217v2"] = V("Conta", "A CONTA DA SEMANA · ARRENDAR", "Exemplo calculado por nós, com a regra dos 5% da lei do arrendamento. Informação geral.", [
    [("h", "Pagaste uma obra de conservação em casa arrendada?", 70), ("p", "Obra de 1 200 € e renda de 750 €.", 44)],
    [("card", "A OBRA MAIS 5%", "1 200 € mais 60 € dá 1 260 €. É o equivalente a 1,68 rendas.")],
    [("card", "MÊS 1", "Deduzes 750 € e não pagas renda.")],
    [("card", "MÊS 2", "Deduzes 510 € e pagas 240 € ao senhorio.")],
    [("pn", "Só se o senhorio não fizer a obra, e depois de avisares com 15 dias e entregares as faturas em 30.", 42)],
], ("Guarda faturas e avisos.", "Mais dicas no site"))
D["20261217v3"] = V("Erro comum", "ERRO COMUM · PROCESSO", "Fonte: Info Imobiliária, «Licença AMI» (30/11/2026), com a Lei n.º 15/2013. Informação geral.", [
    [("h", "Assinar com a imobiliária sem confirmar a licença", 72)],
    [("card", "O ERRO", "Confiar no cartão de visita ou no anúncio, sem pesquisar a empresa.")],
    [("card", "O RISCO", "Se a licença for cancelada, os contratos de mediação em vigor caducam.")],
    [("card", "O QUE FAZER", "Pesquisa a empresa no site do IMPIC e guarda uma captura do resultado.")],
    [("card", "NO CONTRATO", "Confirma o número da licença, a apólice e a seguradora do seguro de responsabilidade civil.")],
], ("Uns minutos que te protegem.", "Como vender casa, passo a passo"))
D["20261217c"] = C("Guia", "GUIA · VENDER", "DISTRATE: QUANTO CUSTA", "Fonte: Info Imobiliária, «Vender casa com crédito por pagar» (2/12/2026), com DECO PROteste e CGD. Informação geral.", [
    [("h", "Distrate: quanto custa?", 84), ("p", "Vender casa com crédito por pagar.", 46)],
    [("card", "A EMISSÃO", "É gratuita. Os bancos não podem cobrar, salvo as duas exceções da Lei n.º 24/2023.")],
    [("card", "CANCELAR A HIPOTECA", "45 € no Predial Online ou 50 € na conservatória, dentro de 30 dias. Quem faz a escritura trata do pedido, em 10 dias.")],
    [("card", "A COMISSÃO DE REEMBOLSO", "Em dezembro de 2026, até 0,5% na taxa variável e até 2% na taxa fixa. O fim da comissão na variável, em 2027, ainda depende de a lei ser publicada.")],
    END("Pede o valor ao banco por escrito."),
])
D["20261217i"] = I("Dado", "O DADO · OBRAS", "Fonte: Código Civil, via Info Imobiliária, «Contrato de empreitada» (1/12/2026). Informação geral.", [
    ("h", "Defeito na obra: quanto tempo tens para reclamar?", 68), ("num", "30 dias", 130),
    ("pn", "Na regra geral, a contar do momento em que descobres o defeito.", 44), ("p", "Em edifícios e imóveis de longa duração, o empreiteiro responde 5 anos após a entrega, com denúncia em 1 ano.", 36)])
# ================= QUI 18/12 =================
D["20261218v1"] = V("Conta", "A CONTA DA SEMANA · CRÉDITO", "Exemplo calculado por nós. 2,81% é os 3,12% menos a subida de 0,31 pontos desde abril.", [
    [("h", "Juros a 3,12%: quanto pesa na prestação?", 74), ("p", "Crédito de 150 000 €, a 30 anos.", 44)],
    [("card", "A 2,81%", "Prestação de 617,14 €.")],
    [("card", "A 3,12%", "Prestação de 642,16 €.")],
    [("card", "A DIFERENÇA", "25,02 € por mês, cerca de 300 € por ano.")],
    [("pn", "Taxa constante, sem seguros nem comissões. A tua prestação depende do indexante e do spread.", 44)],
], ("Simula a tua prestação.", "Calculadora de crédito habitação"))
D["20261218v2"] = V("Conta", "A CONTA DA SEMANA · COMPRAR", "Exemplo calculado por nós, com a regra descrita pelo Santander. Valor base fictício.", [
    [("h", "Leilão eletrónico: que valores contam?", 78), ("p", "Exemplo com valor base de 200 000 €.", 44)],
    [("card", "VALOR DE ABERTURA", "50% do valor base: 100 000 €. A plataforma não aceita menos.")],
    [("card", "VALOR MÍNIMO", "85%: 170 000 €. É a partir daqui que a proposta pode levar logo à venda.")],
    [("card", "A SEGUIR A 170 000 €", "A licitação seguinte tem de superar a mais alta em, pelo menos, 1%: 171 700 €.")],
    [("pn", "Entre 50% e 85%, a licitação é condicional.", 50)],
], ("Define o teu limite antes de licitar.", "Calculadora de custos de aquisição"))
D["20261218v3"] = V("Conta", "A CONTA DA SEMANA · OBRAS", "Exemplo calculado por nós. As percentagens são uma hipótese; o modelo é da DECO PROteste.", [
    [("h", "Obra de 24 000 €: como pagar por fases?", 76), ("p", "Exemplo em quatro fases.", 44)],
    [("card", "NA ASSINATURA: 20%", "4 800 €.")],
    [("card", "COM 50% DA OBRA FEITA: 40%", "9 600 €. Total pago: 14 400 €.")],
    [("card", "NA CONCLUSÃO: 30%", "7 200 €. Total pago: 21 600 €.")],
    [("card", "30 DIAS DEPOIS: 10%", "2 400 €, se não houver defeitos.")],
], ("Não pagues tudo antes de veres a obra.", "Mais dicas no site"))
D["20261218c"] = C("Guia", "GUIA · IMPOSTOS", "PAGAR O IMI", "Fonte: Código do IMI e gov.pt, via Info Imobiliária, «Prazos de pagamento do IMI» (6/12/2026). Informação geral.", [
    [("h", "IMI: e se falhares uma prestação?", 76), ("p", "O que acontece e onde consultar.", 46)],
    [("card", "AS OUTRAS VENCEM", "O Código do IMI prevê que, se não pagares uma prestação no prazo, as restantes vencem logo.")],
    [("card", "JUROS E MULTA", "Pagas juros de mora e, segundo o gov.pt, podes ter de pagar uma multa.")],
    [("card", "ONDE CONSULTAR", "No Portal das Finanças: Consultar Notas de Cobrança ou Pagamentos a decorrer. Ou pede uma segunda via num Serviço de Finanças.")],
    END("Marca as datas no calendário."),
])
D["20261218i"] = I("Dado", "O DADO · ARRENDAR", "Fonte: DL 157/2006 (Lei 13/2019), via Info Imobiliária, «Obras em casa arrendada» (5/12/2026).", [
    ("h", "Senhorio não faz a obra? O inquilino tem prazos", 70), ("pair", ("AVISO PRÉVIO", "15 dias"), ("COMPROVATIVOS", "30 dias")),
    ("pn", "Soma-se 5% ao valor da obra. O senhorio paga em 60 dias, no mínimo, ou deduzes nas rendas.", 42), ("p", "Cumpre os avisos antes de deduzir rendas. Informação geral.", 38)])
# ================= SEX 19/12 =================
D["20261219v1"] = V("Conta", "A CONTA DA SEMANA · VENDER", "Exemplo calculado por nós, com o máximo legal da comissão de reembolso.", [
    [("h", "Vendeste por 250 000 €. Quanto te sobra?", 76), ("p", "Com 140 000 € de capital em dívida ao banco.", 44)],
    [("card", "TAXA VARIÁVEL", "Comissão máxima de 0,5%: 700 €. Sobram 109 300 €.")],
    [("card", "TAXA FIXA", "Comissão máxima de 2%: 2 800 €. Sobram 107 200 €.")],
    [("pn", "Sem contar com o Imposto do Selo da comissão, a comissão da imobiliária, as mais-valias e os custos da escritura.", 42)],
], ("Pede o valor ao banco por escrito.", "Como vender casa, passo a passo"))
D["20261219v2"] = V("Conta", "A CONTA DA SEMANA · CASA E VIDA", "Exemplo calculado por nós, com o fator 0,98 da ERSE. Valores hipotéticos.", [
    [("h", "Que potência contratada precisas?", 80), ("p", "Exemplo ao jantar.", 46)],
    [("card", "APARELHOS LIGADOS", "Forno 2 000 W, placa 1 800 W, máquina de lavar loiça 2 000 W, frigorífico 150 W e televisão 100 W.")],
    [("card", "A SOMA", "6 050 W a dividir por 0,98 dá cerca de 6,17 kVA. O escalão acima é o de 6,9 kVA.")],
    [("card", "SEM A MÁQUINA DE LOIÇA", "4 050 W dá cerca de 4,13 kVA. Chegava o escalão de 4,6 kVA.")],
], ("Faz a conta com os teus aparelhos.", "Mais dicas no site"))
D["20261219v3"] = V("Conta", "A CONTA DA SEMANA · IMPOSTOS", "Exemplo calculado por nós, sem deduções nem reduções. Fonte: Info Imobiliária, «Prazos de pagamento do IMI».", [
    [("h", "Quantas prestações de IMI paga cada casa?", 74), ("p", "Taxas dentro dos limites municipais.", 44)],
    [("card", "VPT DE 25 000 € A 0,30%", "IMI de 75 €. Uma prestação, em maio.")],
    [("card", "VPT DE 100 000 € A 0,35%", "IMI de 350 €. Duas prestações: maio e novembro.")],
    [("card", "VPT DE 140 000 € A 0,40%", "IMI de 560 €. Três prestações: maio, agosto e novembro.")],
    [("pn", "O IMI é o VPT a multiplicar pela taxa do teu município.", 48)],
], ("Confirma o escalão na tua nota.", "Tabela do IMI em 2026"))
D["20261219c"] = C("Guia", "GUIA · PROCESSO", "O QUE A LEI PROÍBE À IMOBILIÁRIA", "Fonte: Info Imobiliária, «Licença AMI» (30/11/2026), com a Lei n.º 15/2013. Informação geral.", [
    [("h", "O que a lei não deixa a uma imobiliária fazer", 70), ("p", "Regras da Lei n.º 15/2013.", 44)],
    [("card", "RECEBER DOS DOIS LADOS", "Não pode receber remuneração do cliente e do destinatário no mesmo negócio.")],
    [("card", "O DINHEIRO DOS COMPRADORES", "O que receba antes do contrato ou do CPCV fica à sua guarda, é devolvido quando pedido e não pode ser usado em proveito próprio.")],
    [("card", "TRABALHAR SEM LICENÇA", "É infração grave. Segundo o texto da lei de 2013, coima de 5 000 € a 30 000 € e possível encerramento do estabelecimento.")],
    END("Confirma a licença no IMPIC."),
])
D["20261219i"] = I("Dado", "O DADO · MERCADO", "Fonte: INE, 25/11/2026, via Info Imobiliária.", [
    ("h", "Avaliação bancária em outubro", 80), ("pair", ("APARTAMENTOS", "2 670 €/m²"), ("MORADIAS", "1 640 €/m²")),
    ("pn", "Medianas nacionais das avaliações feitas em pedidos de crédito.", 44), ("p", "Não é o preço de venda: é o valor que o banco atribui para decidir quanto financia.", 38)])
# ================= SÁB 20/12 =================
D["20261220v1"] = V("Conta", "A CONTA DA SEMANA · CRÉDITO", "Exemplo calculado por nós. Pressupostos hipotéticos; o limite do teu banco pode ser outro.", [
    [("h", "E se o banco avaliar a casa abaixo do preço?", 74), ("p", "Apartamento de 80 m², com a mediana de outubro.", 44)],
    [("card", "A AVALIAÇÃO", "80 m² × 2 282 €/m² dá 182 560 €. O preço combinado é de 200 000 €.")],
    [("card", "O CRÉDITO", "Com financiamento de 90% do menor valor: 164 304 € e não 180 000 €.")],
    [("card", "A ENTRADA", "Sobe de 20 000 € para 35 696 €. Mais 15 696 €.")],
], ("Conta com margem na entrada.", "Calculadora de custos de aquisição"))
D["20261220v2"] = V("Conta", "A CONTA DA SEMANA · MERCADO", "Exemplo calculado por nós. Fonte: INE (estudo de 3/12/2026), via ECO.", [
    [("h", "Casa de 80 m²: quanto mudou desde 2021?", 76), ("p", "Com as medianas nacionais do INE.", 44)],
    [("card", "O PREÇO", "103 760 € em 2021. 166 080 € em 2025. Mais 62 320 €.")],
    [("card", "A RENDA", "504,80 € por mês em 2021. 743,20 € em 2025. Mais 238,40 €.")],
    [("pn", "Exemplo ilustrativo: as casas reais ficam muito acima ou abaixo das medianas.", 46)],
], ("Compara arrendar com comprar.", "Calculadora arrendar ou comprar"))
D["20261220v3"] = V("Conta", "A CONTA DA SEMANA · COMPRAR", "Exemplo calculado por nós, com VPT fictício. Fonte: Info Imobiliária, «Comprar casa em leilão».", [
    [("h", "Leilão: o Imposto do Selo pode sair mais barato", 72), ("p", "Casa com VPT de 150 000 €.", 44)],
    [("card", "COMPRA NORMAL, A 105 000 €", "A base é o maior valor entre o preço e o VPT: 150 000 €. Selo de 0,8%: 1 200 €.")],
    [("card", "LEILÃO DAS FINANÇAS, A 105 000 €", "Na arrematação judicial ou administrativa, a base é o preço. Selo de 840 €.")],
    [("card", "CARTA FECHADA, A 75 000 €", "Selo de 600 €.")],
    [("pn", "Regra do artigo 12.º do Código do IMT. As isenções e o IMT dependem do teu caso.", 42)],
], ("Faz as contas todas antes de licitar.", "Calculadora de custos de aquisição"))
D["20261220c"] = C("Guia", "GUIA · ARRENDAR", "CASA ARRENDADA COM PROBLEMAS", "Fonte: Info Imobiliária, «Obras em casa arrendada» (5/12/2026), com DECO PROteste. Informação geral.", [
    [("h", "Problema em casa arrendada: o que fazer?", 72), ("p", "Três passos, por ordem.", 44)],
    [("card", "1. AVISA POR ESCRITO", "Carta registada ou e-mail, com fotografias e a data desde quando o problema existe.")],
    [("card", "2. SE FOR URGENTE", "Numa rotura ou fuga, podes reparar e pedir o reembolso ao senhorio. Avisa-o logo e guarda faturas e fotografias.")],
    [("card", "3. SE A CASA PERDE QUALIDADE", "Podes negociar por escrito uma redução da renda, proporcional ao prejuízo. Sem resposta, Julgado de Paz ou tribunal.")],
    END("Guarda todas as provas."),
])
D["20261220i"] = I("Dado", "O DADO · CRÉDITO", "Fonte: Banco de Portugal, via ECO (2/12/2026) e Info Imobiliária.", [
    ("h", "Crédito habitação em outubro: novo ou renegociado?", 68), ("pair", ("CONTRATOS NOVOS", "3,14%"), ("RENEGOCIAÇÕES", "3,08%")),
    ("pn", "Taxa média em outubro. Renegociar saiu mais barato do que contratar de novo.", 42), ("p", "É uma média: a tua taxa depende do banco, do spread e do tipo de taxa.", 38)])
