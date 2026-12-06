"""Plano de 14 a 20/12/2026: horas (Lisboa), assuntos, fontes, legendas e títulos YouTube.
Uso: python3 plano_20261214.py -> escreve plan_20261214.json (UTC calculado com zoneinfo)."""
import json, datetime as dt
from zoneinfo import ZoneInfo
LEG = "Informação geral. Confirma com um advogado ou solicitador."
TAIL = "\n\nInfo Imobiliária, by OMNI"
LINK = "infoimobiliaria.com\n(Link também na bio.)"
def cap(lines, fonte, tags, leg=True):
    t = "\n".join(lines) + "\n\n" + LINK + "\n\nFonte: " + fonte
    if leg: t += "\n" + LEG
    return t + TAIL + "\n\n" + " ".join("#" + x for x in tags)
S_LEI = "Info Imobiliária, «Comprar casa em leilão: como funciona e o que verificar antes de licitar» (3/12/2026)."
S_ARR = "Info Imobiliária, «Obras em casa arrendada: quem paga e o que o inquilino pode fazer» (5/12/2026)."
S_EMP = "Info Imobiliária, «Contrato de empreitada para obras em casa: quando é obrigatório e o que deve constar» (1/12/2026)."
S_IMI = "Info Imobiliária, «Prazos de pagamento do IMI: quantas prestações pagas e quando» (6/12/2026)."
S_AMI = "Info Imobiliária, «Como verificar se uma imobiliária tem licença AMI antes de assinar» (30/11/2026)."
S_POT = "Info Imobiliária, «Potência contratada: como escolher o escalão certo para a tua casa» (4/12/2026), com a ERSE."
S_DIS = "Info Imobiliária, «Vender casa com crédito habitação por pagar: como funciona o distrate e quanto custa» (2/12/2026)."
S_INE = "INE, via ECO (3/12/2026), e Info Imobiliária, «Preço das casas subiu 60% entre 2021 e 2025, segundo o INE» (4/12/2026)."
S_JUR = "Banco de Portugal, via ECO (2/12/2026), e Info Imobiliária (4/12/2026)."
S_AVA = "INE (25/11/2026), via Info Imobiliária (3/12/2026)."
P = {}
def add(k, hora, tipo, assunto, fonte, lines, tags, leg=True, yt=None):
    P[k] = dict(hora=hora, tipo=tipo, assunto=assunto, fonte=fonte, legenda=cap(lines, fonte, tags, leg), yt=yt)
# ---- DOM 14
add("20261214v1", "09:30", "video", "Juros do crédito habitação: 3,12% em outubro", S_JUR, [
    "Juros do crédito habitação: 3,12% em outubro.",
    "É a taxa média dos novos empréstimos, mais 0,04 pontos percentuais do que em setembro.",
    "É a sétima subida seguida, desde abril: mais 0,31 pontos percentuais em sete meses.",
    "Já não se via este valor desde março de 2025.",
    "A média da zona euro foi de 3,69%, e Portugal tem a quinta taxa mais baixa.",
    "É uma média de contratos novos, não a taxa do teu crédito."], ["créditohabitação", "juros", "bancodeportugal", "prestação", "infoimobiliária"], False,
    "Juros do crédito habitação sobem para 3,12% em outubro")
add("20261214v2", "13:45", "video", "Casas em leilão: quem as vende", S_LEI, [
    "Casas em leilão: quem as vende?",
    "Em regra, são imóveis penhorados.",
    "Vende a entidade que cobra a dívida: Finanças, Segurança Social, um banco ou um processo de execução.",
    "Nas Finanças, o leilão eletrónico parte de 70% do VPT. Sem propostas, pode seguir carta fechada com base de 50% do VPT.",
    "Nos bancos, a compra faz-se como uma venda normal."], ["leilão", "comprarcasa", "imobiliário", "vpt", "infoimobiliária"], True,
    "Casas em leilão: quem as vende e por que valor parte o leilão")
add("20261214v3", "20:00", "video", "Obras em casa arrendada: quem paga", S_ARR, [
    "Obras em casa arrendada: quem paga?",
    "O senhorio paga as obras de conservação da casa (artigo 1074.º do Código Civil).",
    "Tu pagas os danos que causares. A casa devolve-se como a recebeste, salvo o desgaste normal.",
    "Avisa sempre por escrito, com fotografias: carta registada ou e-mail.",
    "O contrato pode ter regras próprias."], ["arrendamento", "inquilino", "senhorio", "obras", "infoimobiliária"], True,
    "Obras em casa arrendada: quem paga, o senhorio ou o inquilino?")
add("20261214c", "11:30", "carrossel", "Contrato de empreitada: o que tem de ter", S_EMP, [
    "Contrato de empreitada: o que tem de ter.",
    "Acima de 20 000 € tem de ser escrito: 10% de 200 000 €, o limite da classe 1 dos alvarás.",
    "Os cinco elementos mínimos: partes, alvará ou certificado, objeto, valor e prazo.",
    "Vale a pena juntar materiais, pagamentos por fases e autorização escrita para trabalhos a mais.",
    "Confirma o alvará ou certificado do empreiteiro no site do IMPIC."], ["obras", "empreitada", "casa", "contrato", "infoimobiliária"])
add("20261214i", "16:15", "imagem", "IMI: 500 € ainda são duas prestações", S_IMI, [
    "Uma nota de IMI de exatamente 500 € paga-se em duas prestações.",
    "Maio e novembro.",
    "Só acima de 500 € há três prestações: maio, agosto e novembro.",
    "Até 100 € paga-se tudo em maio.",
    "A data que manda é a que vem na tua nota de cobrança."], ["imi", "impostos", "imóveis", "finanças", "infoimobiliária"])
# ---- SEG 15
add("20261215v1", "10:15", "video", "Licença AMI: é da empresa, não do agente", S_AMI, [
    "Licença AMI: a licença das imobiliárias.",
    "É concedida pelo IMPIC às empresas de mediação imobiliária. Sem ela, a empresa não pode exercer.",
    "A licença é da empresa, não de cada agente. Quem responde perante ti é a imobiliária.",
    "Pesquisa gratuita no site do IMPIC, por nome, número de licença ou NIF.",
    "O número tem de constar nos contratos, nos anúncios e na correspondência."], ["licençaAMI", "imobiliária", "IMPIC", "vendercasa", "infoimobiliária"], True,
    "Licença AMI: o que é e como confirmar se a imobiliária a tem")
add("20261215v2", "14:30", "video", "Potência contratada: o que é", S_POT, [
    "Potência contratada: o limite de aparelhos ligados ao mesmo tempo.",
    "Paga-se todos os dias, mesmo que não gastes um único kWh.",
    "Nas casas há 13 escalões, de 1,15 a 41,4 kVA. Os mais contratados são os de 3,45 e 6,9 kVA.",
    "Se o quadro dispara várias vezes por semana, estás curto. Se nunca dispara, podes estar a pagar folga a mais."], ["potênciacontratada", "eletricidade", "faturadaluz", "casa", "infoimobiliária"], False,
    "Potência contratada: o que é e como se paga")
add("20261215v3", "19:30", "video", "Vender casa com crédito por pagar: passo a passo", S_DIS, [
    "Vender casa com crédito por pagar, passo a passo.",
    "1. Pede ao banco, por escrito, o capital em dívida e a comissão de reembolso.",
    "2. Avisa o banco: o pré-aviso do reembolso total é de 10 dias úteis.",
    "3. Pede o distrate pelo menos 10 dias antes da escritura.",
    "4. Na escritura, o banco confirma o pagamento e entrega o distrate. A emissão é gratuita."], ["vendercasa", "distrate", "créditohabitação", "hipoteca", "infoimobiliária"], True,
    "Vender casa com crédito por pagar: passo a passo e distrate")
add("20261215c", "12:15", "carrossel", "Casas e rendas: 3 números do estudo do INE", S_INE, [
    "Casas e rendas: 3 números do estudo do INE.",
    "Zonas muito povoadas: 2 797 €/m² em 2025, cerca de três vezes o valor das zonas pouco povoadas (938 €/m²).",
    "Entre 16 cidades, Setúbal lidera com mais 78,29% no preço de venda. A renda mais alta é a de Lisboa: 14,62 €/m².",
    "Não residentes pagaram uma mediana de 2 764,98 €/m², contra 2 051,28 € dos residentes: cerca de 35% mais.",
    "São medianas por metro quadrado, não o preço de uma casa concreta."], ["ine", "preçodascasas", "rendas", "mercadoimobiliário", "infoimobiliária"], False)
add("20261215i", "17:00", "imagem", "Leilão: 15 dias para pagar", S_LEI, [
    "Ganhaste o leilão. Quanto tempo tens para pagar?",
    "Nos processos executivos, 15 dias depois da notificação para depositar o preço.",
    "Precisar de crédito não suspende o prazo.",
    "Fala com o banco antes de licitar."], ["leilão", "comprarcasa", "créditohabitação", "imobiliário", "infoimobiliária"])
# ---- TER 16
add("20261216v1", "09:00", "video", "Avaliação bancária: 2 282 €/m² em outubro", S_AVA, [
    "Avaliação bancária: 2 282 €/m² em outubro.",
    "É um novo máximo, mas só mais 4 € do que em setembro.",
    "Face a um ano antes, a subida foi de 12,7%, contra 14,2% em setembro: o ritmo abrandou.",
    "Foram cerca de 31,4 mil avaliações, menos 7,4% do que em outubro de 2025.",
    "Se o banco avaliar a casa abaixo do preço, é a avaliação que manda no crédito."], ["avaliaçãobancária", "ine", "créditohabitação", "preçodascasas", "infoimobiliária"], False,
    "Avaliação bancária sobe para 2 282 €/m² em outubro")
add("20261216v2", "13:15", "video", "IMI: quantas prestações pagas", S_IMI, [
    "IMI: quantas prestações pagas?",
    "Até 100 €: pagas tudo em maio.",
    "Entre 100 € e 500 €: duas prestações, em maio e novembro.",
    "Acima de 500 €: três prestações, em maio, agosto e novembro.",
    "Na habitação própria e permanente, o escalão do casal conta pelo total do imposto.",
    "Podes sempre pagar tudo no prazo da primeira prestação."], ["imi", "impostos", "imóveis", "finanças", "infoimobiliária"], True,
    "IMI: quantas prestações pagas e em que meses")
add("20261216v3", "21:00", "video", "Obra de 24 000 €: contrato escrito", "Info Imobiliária, «Contrato de empreitada para obras em casa: quando é obrigatório e o que deve constar» (1/12/2026). Exemplo calculado por nós.", [
    "Obra de 24 000 €: tens de ter contrato escrito?",
    "O limite é de 20 000 €: 10% de 200 000 €, o limite da classe 1 dos alvarás.",
    "Passando o limite, o contrato tem de ser escrito, e a empresa guarda-o 10 anos.",
    "Numa obra de 5 000 € a lei não obriga, mas escreve na mesma.",
    "Sem papel, só tens mensagens soltas para provar o que foi combinado."], ["obras", "empreitada", "casa", "contrato", "infoimobiliária"], True,
    "Obra em casa: a partir de que valor o contrato tem de ser escrito?")
add("20261216c", "15:45", "carrossel", "Casa em leilão: o que verificar antes de licitar", S_LEI, [
    "Casa em leilão: o que verificar antes de licitar.",
    "A certidão do registo mostra penhoras, hipotecas, usufrutos e litígios. Custa 15 € online e 20 € numa conservatória.",
    "Cônjuge, filhos e pais do proprietário têm direito de remição. Um inquilino com contrato de mais de dois anos tem preferência.",
    "Visita a casa, vê se está ocupada e se tem licença de utilização.",
    "Fixa um limite antes de licitar."], ["leilão", "comprarcasa", "imobiliário", "penhora", "infoimobiliária"])
add("20261216i", "17:30", "imagem", "Potência contratada: 20 a 30 € por escalão", S_POT, [
    "Baixar um escalão da potência contratada pode poupar entre 20 € e 30 € por ano.",
    "É a regra da ERSE para potências até 6,9 kVA.",
    "Depende do contrato, do IVA e do ciclo horário.",
    "Quem tem tarifa social poupa menos."], ["potênciacontratada", "eletricidade", "erse", "casa", "infoimobiliária"], False)
# ---- QUA 17
add("20261217v1", "10:30", "video", "Casas 60% mais caras desde 2021", S_INE, [
    "Casas 60% mais caras desde 2021, segundo o INE.",
    "O preço mediano de venda passou de 1 297 para 2 076 €/m² entre 2021 e 2025: mais 60,05%.",
    "As rendas dos novos contratos subiram de 6,31 para 9,29 €/m²: mais 47,23%.",
    "O número de novos contratos de arrendamento subiu 10,11%.",
    "São medianas nacionais, não o preço da tua casa."], ["ine", "preçodascasas", "rendas", "mercadoimobiliário", "infoimobiliária"], False,
    "Casas 60% mais caras desde 2021: o que mostra o INE")
add("20261217v2", "14:00", "video", "Obra urgente em casa arrendada: a conta", "Info Imobiliária, «Obras em casa arrendada: quem paga e o que o inquilino pode fazer» (5/12/2026). Exemplo calculado por nós.", [
    "Pagaste uma obra de conservação em casa arrendada?",
    "Exemplo: obra de 1 200 € e renda de 750 €.",
    "Soma-se 5% ao valor da obra: 1 260 €, o equivalente a 1,68 rendas.",
    "Mês 1: deduzes 750 € e não pagas renda. Mês 2: deduzes 510 € e pagas 240 €.",
    "Só se o senhorio não fizer a obra, depois de avisares com 15 dias e entregares as faturas em 30."], ["arrendamento", "inquilino", "senhorio", "obras", "infoimobiliária"], True,
    "Obra em casa arrendada: como recuperar o dinheiro nas rendas")
add("20261217v3", "20:30", "video", "Erro comum: assinar sem confirmar a licença AMI", S_AMI, [
    "Erro comum: assinar com a imobiliária sem confirmar a licença.",
    "Se a licença for cancelada, os contratos de mediação em vigor caducam.",
    "Pesquisa a empresa no site do IMPIC e guarda uma captura do resultado.",
    "Confirma no contrato o número da licença, a apólice e a seguradora do seguro de responsabilidade civil."], ["licençaAMI", "imobiliária", "IMPIC", "vendercasa", "infoimobiliária"], True,
    "Erro comum: assinar com a imobiliária sem confirmar a licença AMI")
add("20261217c", "11:45", "carrossel", "Distrate: quanto custa", S_DIS, [
    "Distrate: quanto custa?",
    "A emissão é gratuita. Os bancos não podem cobrar, salvo as duas exceções da Lei n.º 24/2023.",
    "Cancelar a hipoteca custa 45 € no Predial Online ou 50 € na conservatória, dentro de 30 dias.",
    "Em dezembro de 2026, a comissão de reembolso é de até 0,5% na taxa variável e até 2% na taxa fixa.",
    "O fim da comissão na taxa variável, em 2027, ainda depende de a lei ser publicada."], ["distrate", "vendercasa", "hipoteca", "créditohabitação", "infoimobiliária"])
add("20261217i", "16:30", "imagem", "Defeito na obra: 30 dias para reclamar", S_EMP, [
    "Defeito na obra: quanto tempo tens para reclamar?",
    "Na regra geral, 30 dias a contar do momento em que descobres o defeito.",
    "Em edifícios e imóveis de longa duração, o empreiteiro responde 5 anos após a entrega, com denúncia no prazo de 1 ano."], ["obras", "empreitada", "casa", "defeitos", "infoimobiliária"])
# ---- QUI 18
add("20261218v1", "09:45", "video", "Juros a 3,12%: quanto pesa na prestação", "Banco de Portugal, via ECO (2/12/2026), e Info Imobiliária (4/12/2026). Exemplo calculado por nós.", [
    "Juros a 3,12%: quanto pesa na prestação?",
    "Exemplo: crédito de 150 000 €, a 30 anos, taxa constante, sem seguros nem comissões.",
    "A 2,81% (os 3,12% menos a subida de 0,31 pontos desde abril): 617,14 € por mês.",
    "A 3,12%: 642,16 € por mês.",
    "A diferença é de 25,02 € por mês, cerca de 300 € por ano."], ["créditohabitação", "juros", "prestação", "simulação", "infoimobiliária"], False,
    "Juros a 3,12%: quanto pesa na prestação de 150 000 €")
add("20261218v2", "13:30", "video", "Leilão eletrónico: que valores contam", "Info Imobiliária, «Comprar casa em leilão: como funciona e o que verificar antes de licitar» (3/12/2026), com a regra descrita pelo Santander. Exemplo calculado por nós.", [
    "Leilão eletrónico: que valores contam?",
    "Exemplo com valor base fictício de 200 000 €.",
    "Valor de abertura: 50%, ou seja, 100 000 €.",
    "Valor mínimo: 85%, ou seja, 170 000 €.",
    "A licitação seguinte tem de superar a mais alta em, pelo menos, 1%: 171 700 €."], ["leilão", "comprarcasa", "imobiliário", "eleilões", "infoimobiliária"], True,
    "Leilão eletrónico de casas: valor de abertura, mínimo e licitação")
add("20261218v3", "19:45", "video", "Obra de 24 000 €: pagar por fases", "Info Imobiliária, «Contrato de empreitada para obras em casa: quando é obrigatório e o que deve constar» (1/12/2026), com o modelo da DECO PROteste. Exemplo calculado por nós.", [
    "Obra de 24 000 €: como pagar por fases?",
    "Na assinatura, 20%: 4 800 €.",
    "Com 50% da obra feita, 40%: 9 600 €. Total pago: 14 400 €.",
    "Na conclusão, 30%: 7 200 €. Total pago: 21 600 €.",
    "30 dias depois, 10%: 2 400 €, se não houver defeitos.",
    "As percentagens são uma hipótese nossa."], ["obras", "empreitada", "casa", "contrato", "infoimobiliária"], True,
    "Obra em casa de 24 000 €: como organizar os pagamentos por fases")
add("20261218c", "15:15", "carrossel", "IMI: e se falhares uma prestação", S_IMI, [
    "IMI: e se falhares uma prestação?",
    "O Código do IMI prevê que, se não pagares uma prestação no prazo, as restantes vencem logo.",
    "Pagas juros de mora e, segundo o gov.pt, podes ter de pagar uma multa.",
    "Consulta no Portal das Finanças: Consultar Notas de Cobrança ou Pagamentos a decorrer.",
    "Ou pede uma segunda via num Serviço de Finanças."], ["imi", "impostos", "imóveis", "finanças", "infoimobiliária"])
add("20261218i", "17:15", "imagem", "Obra em casa arrendada: prazos do inquilino", S_ARR, [
    "Senhorio não faz a obra de conservação? O inquilino tem prazos.",
    "Aviso prévio: 15 dias. Comprovativos da despesa: 30 dias.",
    "Soma-se 5% ao valor da obra.",
    "O senhorio paga num prazo não inferior a 60 dias, ou deduzes nas rendas seguintes.",
    "Cumpre os avisos antes de deduzir rendas."], ["arrendamento", "inquilino", "senhorio", "obras", "infoimobiliária"])
# ---- SEX 19
add("20261219v1", "10:00", "video", "Vender com 140 000 € em dívida: quanto sobra", "Info Imobiliária, «Vender casa com crédito habitação por pagar: como funciona o distrate e quanto custa» (2/12/2026). Exemplo calculado por nós.", [
    "Vendeste por 250 000 €. Quanto te sobra?",
    "Exemplo com 140 000 € de capital em dívida ao banco.",
    "Taxa variável, comissão máxima de 0,5%: 700 €. Sobram 109 300 €.",
    "Taxa fixa, comissão máxima de 2%: 2 800 €. Sobram 107 200 €.",
    "Sem contar com o Imposto do Selo da comissão, a imobiliária, as mais-valias e a escritura."], ["vendercasa", "distrate", "créditohabitação", "hipoteca", "infoimobiliária"], True,
    "Vender casa com crédito por pagar: quanto te sobra depois do banco")
add("20261219v2", "14:45", "video", "Que potência contratada precisas: a conta", "Info Imobiliária, «Potência contratada: como escolher o escalão certo para a tua casa» (4/12/2026), com a ERSE. Exemplo calculado por nós.", [
    "Que potência contratada precisas?",
    "Exemplo ao jantar, com valores hipotéticos: forno 2 000 W, placa 1 800 W, máquina de lavar loiça 2 000 W, frigorífico 150 W e televisão 100 W.",
    "A soma é de 6 050 W. A dividir por 0,98, dá cerca de 6,17 kVA: o escalão acima é o de 6,9 kVA.",
    "Sem a máquina de loiça, são 4 050 W, cerca de 4,13 kVA: chegava o escalão de 4,6 kVA."], ["potênciacontratada", "eletricidade", "faturadaluz", "casa", "infoimobiliária"], False,
    "Potência contratada: a conta para escolher o escalão certo")
add("20261219v3", "20:15", "video", "IMI: que escalão apanha cada casa", "Info Imobiliária, «Prazos de pagamento do IMI: quantas prestações pagas e quando» (6/12/2026). Exemplo calculado por nós.", [
    "Quantas prestações de IMI paga cada casa?",
    "VPT de 25 000 € a 0,30%: IMI de 75 €. Uma prestação.",
    "VPT de 100 000 € a 0,35%: IMI de 350 €. Duas prestações.",
    "VPT de 140 000 € a 0,40%: IMI de 560 €. Três prestações.",
    "Sem deduções nem reduções. A taxa é a do teu município."], ["imi", "impostos", "imóveis", "finanças", "infoimobiliária"], True,
    "IMI: quantas prestações paga cada casa, com exemplos")
add("20261219c", "11:15", "carrossel", "O que a lei proíbe à imobiliária", S_AMI, [
    "O que a lei não deixa a uma imobiliária fazer.",
    "Não pode receber remuneração do cliente e do destinatário no mesmo negócio.",
    "O dinheiro que receba antes do contrato ou do CPCV fica à sua guarda e é devolvido quando pedido.",
    "Trabalhar sem licença é infração grave: segundo o texto da lei de 2013, coima de 5 000 € a 30 000 €.",
    "Confirma sempre a licença no site do IMPIC."], ["imobiliária", "licençaAMI", "IMPIC", "vendercasa", "infoimobiliária"])
add("20261219i", "16:45", "imagem", "Avaliação bancária: apartamentos e moradias", S_AVA, [
    "Avaliação bancária em outubro.",
    "Apartamentos: 2 670 €/m². Moradias: 1 640 €/m².",
    "São medianas nacionais das avaliações feitas em pedidos de crédito.",
    "Não é o preço de venda: é o valor que o banco atribui para decidir quanto financia."], ["avaliaçãobancária", "ine", "créditohabitação", "preçodascasas", "infoimobiliária"], False)
# ---- SÁB 20
add("20261220v1", "09:15", "video", "Avaliação abaixo do preço: a conta", "INE (25/11/2026) e Info Imobiliária (3/12/2026). Exemplo calculado por nós, com pressupostos hipotéticos.", [
    "E se o banco avaliar a casa abaixo do preço?",
    "Exemplo: apartamento de 80 m², com a mediana de outubro de 2 282 €/m².",
    "Avaliação: 182 560 €. Preço combinado: 200 000 €.",
    "Com financiamento de 90% do menor valor, o crédito é de 164 304 € e não de 180 000 €.",
    "A entrada sobe de 20 000 € para 35 696 €: mais 15 696 €."], ["avaliaçãobancária", "créditohabitação", "comprarcasa", "entrada", "infoimobiliária"], False,
    "E se o banco avaliar a casa abaixo do preço? A conta da entrada")
add("20261220v2", "13:00", "video", "Casa de 80 m²: preço e renda desde 2021", "INE, via ECO (3/12/2026), e Info Imobiliária (4/12/2026). Exemplo calculado por nós.", [
    "Casa de 80 m²: quanto mudou desde 2021?",
    "Com as medianas nacionais do INE por metro quadrado.",
    "Preço: 103 760 € em 2021 e 166 080 € em 2025. Mais 62 320 €.",
    "Renda: 504,80 € por mês em 2021 e 743,20 € em 2025. Mais 238,40 €.",
    "Exemplo ilustrativo: as casas reais ficam muito acima ou abaixo das medianas."], ["ine", "preçodascasas", "rendas", "mercadoimobiliário", "infoimobiliária"], False,
    "Casa de 80 m²: quanto subiram o preço e a renda desde 2021")
add("20261220v3", "21:00", "video", "Leilão: Imposto do Selo sobre o preço", "Info Imobiliária, «Comprar casa em leilão: como funciona e o que verificar antes de licitar» (3/12/2026), com o Código do IMT (art. 12.º). Exemplo calculado por nós.", [
    "Leilão: o Imposto do Selo pode sair mais barato.",
    "Exemplo com VPT fictício de 150 000 € e Selo de 0,8%.",
    "Compra normal por 105 000 €: a base é o maior valor entre o preço e o VPT, 150 000 €. Selo de 1 200 €.",
    "Leilão das Finanças a 105 000 €: na arrematação, a base é o preço. Selo de 840 €.",
    "Carta fechada a 75 000 €: Selo de 600 €.",
    "As isenções e o IMT dependem do teu caso."], ["leilão", "comprarcasa", "impostodoselo", "imt", "infoimobiliária"], True,
    "Casa em leilão: como muda o Imposto do Selo na arrematação")
add("20261220c", "12:00", "carrossel", "Casa arrendada com problemas: o que fazer", S_ARR, [
    "Problema em casa arrendada: o que fazer?",
    "1. Avisa por escrito: carta registada ou e-mail, com fotografias.",
    "2. Se for urgente, como uma rotura, podes reparar e pedir o reembolso ao senhorio. Guarda faturas e fotografias.",
    "3. Se a casa perde qualidade, podes negociar por escrito uma redução da renda, proporcional ao prejuízo.",
    "Sem resposta: Julgado de Paz ou tribunal."], ["arrendamento", "inquilino", "senhorio", "obras", "infoimobiliária"])
add("20261220i", "16:00", "imagem", "Crédito: novos contratos 3,14% e renegociações 3,08%", S_JUR, [
    "Crédito habitação em outubro: novo ou renegociado?",
    "Contratos novos: 3,14%. Renegociações: 3,08%.",
    "Renegociar saiu mais barato do que contratar de novo.",
    "É uma média: a tua taxa depende do banco, do spread e do tipo de taxa."], ["créditohabitação", "juros", "renegociar", "bancodeportugal", "infoimobiliária"], False)

assert not any("—" in v["legenda"] for v in P.values()), "travessão"
assert all(len(v["yt"]) <= 100 for v in P.values() if v["yt"])
assert all(len([t for t in v["legenda"].split("\n\n")[-1].split()]) == 5 for v in P.values())

def utc(key, minutos=0):
    d = dt.date(int(key[:4]), int(key[4:6]), int(key[6:8])); h, m = map(int, P[key]["hora"].split(":"))
    l = dt.datetime(d.year, d.month, d.day, h, m, tzinfo=ZoneInfo("Europe/Lisbon")) + dt.timedelta(minutes=minutos)
    return l.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:00.000Z")

def entradas(commit, existe=lambda f: True):
    out = []
    for k, v in P.items():
        d = k[:8]; t = k[8:]
        base = f"infoimobiliaria-{d}-"
        if t.startswith("v"):
            fs = [base + f"video-{t[1]}.mp4"]; st = [dict(ficheiros=fs, scheduledAt_utc=utc(k, 25), nota="reutiliza o mp4 (info/m/)")]
        elif t == "c":
            fs = [base + f"carrossel-{i}.jpg" for i in range(1, 6)]
            st = [dict(ficheiros=[f.replace(".jpg", "-story.jpg")], scheduledAt_utc=utc(k, 30 + 12 * i)) for i, f in enumerate(fs)]
        else:
            fs = [base + "imagem.jpg"]; st = [dict(ficheiros=[fs[0].replace(".jpg", "-story.jpg")], scheduledAt_utc=utc(k, 30))]
        e = dict(data=f"{d[:4]}-{d[4:6]}-{d[6:]}", hora_lisboa=v["hora"], scheduledAt_utc=utc(k), tipo=v["tipo"], assunto=v["assunto"], fonte=v["fonte"],
                 ficheiros=fs, commit=commit, legenda=v["legenda"], stories=st)
        if v["yt"]: e["titulo_youtube"] = v["yt"]
        e["estado"] = "pronto"; e["stories_estado"] = "por agendar"
        out.append(e)
    return sorted(out, key=lambda e: e["scheduledAt_utc"])
if __name__ == "__main__":
    es = entradas("PROVISORIO")
    print(len(es), es[0]["scheduledAt_utc"], es[-1]["scheduledAt_utc"])
    from collections import Counter
    print(Counter(e["tipo"] for e in es), Counter(e["data"] for e in es))
    # sem colisões de minuto entre peças principais do mesmo dia
    ts = [e["scheduledAt_utc"] for e in es]; assert len(ts) == len(set(ts))
