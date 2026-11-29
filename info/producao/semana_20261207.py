# Info Imobiliária - 07 a 13/12/2026. Factos lidos no site a 29/11/2026 (artigos publicados); contas verificadas abaixo.
import datetime as dt
from zoneinfo import ZoneInfo
from modelos import V, C, I, END

pm = lambda P, t, n=360: (lambda r: P * r / (1 - (1 + r) ** -n))(t / 12)
fm = lambda v: f"{v:,.2f}".replace(",", " ").replace(".", ",")
# transferência de crédito: 120 000 €, 300 meses, 4,0% -> 3,2%
assert fm(pm(120000, .04, 300)) == "633,40" and fm(pm(120000, .032, 300)) == "581,61"
poup = pm(120000, .04, 300) - pm(120000, .032, 300)
assert fm(poup) == "51,79"
assert 120000 * .005 == 600 and 120000 * .02 == 2400
assert [round(c / round(poup, 2), 1) for c in (600, 900, 2400, 2700)] == [11.6, 17.4, 46.3, 52.1]
# IRS das rendas
assert 900 * 12 == 10800 and 420 + 600 + 1000 == 2020 and 10800 - 2020 == 8780
assert [round(8780 * x) for x in (.10, .25, .15, .05)] == [878, 2195, 1317, 439] and 2195 - 878 == 1317
assert 2.5 * 920 == 2300
# caução
assert 800 * 2 == 1600 and 1600 + 1600 == 3200 and 140 + 190 + 52 == 382 and 750 * 2 - 382 == 1118
# multirriscos
assert 150000 * .8 == 120000 and 30000 * 120000 / 150000 == 24000 and 30000 - 24000 == 6000
# seguro de vida dentro/fora do banco
a, b = pm(150000, .04), pm(150000, .041)
assert fm(a) == "716,12" and fm(b) == "724,80"
dif = round(b - a, 2); assert fm(dif) in ("8,68", "8,67")
DIF = fm(dif)
assert round(dif * 12) == 104 and round((b - a) * 360) == 3123 and 25 * 12 == 300 and 300 * 30 == 9000
# condomínio: permilagem
assert 250 + 200 + 150 == 600 and 250 + 200 + 150 + 150 == 750 and 250 + 200 + 125 == 575 and round(1000 * 2 / 3, 2) == 666.67
# sinal
assert 250000 * .10 == 25000 and 250000 * .20 == 50000 and 25000 * 2 == 50000

D = {}
# ================= SEG 07/12 =================
D["20261207v1"] = V("Pergunta", "PERGUNTA DA SEMANA · CRÉDITO", "Informação geral. Cada banco avalia o teu caso.", [
    [("h", "Posso transferir o crédito habitação para outro banco?", 70)],
    [("card", "QUANDO", "A qualquer momento, sem período de fidelização, se não estiveres em incumprimento.")],
    [("card", "O BANCO NOVO", "Analisa-te como cliente novo: rendimentos, avaliação da casa e limites do Banco de Portugal.")],
    [("card", "O BANCO ATUAL", "Não pode recusar o pedido, salvo incumprimento.")],
    [("pn", "Antes de mudar, tenta renegociar o spread com o teu banco.", 44)],
], ("Pede propostas por escrito.", "Calculadora de crédito habitação"))
D["20261207v2"] = V("Conta", "A CONTA DA SEMANA · ARRENDAR", "Exemplo calculado. Renda de 800 € e os limites da lei.", [
    [("h", "Caução e rendas antecipadas: quanto pagas à entrada?", 70), ("p", "Renda de 800 € por mês.", 46)],
    [("card", "CAUÇÃO: ATÉ 2 RENDAS", "1 600 €. É devolvida no fim do contrato, descontado o que for devido.")],
    [("card", "RENDAS ANTECIPADAS: ATÉ 2 MESES", "Mais 1 600 €, que se abatem nas rendas desses meses.")],
    [("card", "À CABEÇA", "3 200 €, antes de contar com a renda do mês de entrada.")],
    [("pn", "Artigo 1076.º do Código Civil. Soma tudo antes de assinar.", 44)],
], ("Faz as contas antes de assinar.", "Arrendar ou comprar"))
D["20261207v3"] = V("Checklist", "CHECKLIST · CASA E VIDA", "Informação geral. Para obras ou impermeabilização, consulta um especialista.", [
    [("h", "Bolor e vidros embaciados? Começa por aqui", 74)],
    [("chk", "Ventila todos os dias"), ("chk", "Usa os extratores na cozinha e na casa de banho"), ("chk", "Tapa os tachos ao cozinhar")],
    [("chk", "Evita secar roupa dentro de casa"), ("chk", "Aquece a casa de forma regular"), ("card", "HUMIDADE IDEAL", "Entre 40% e 60% de humidade relativa.")],
], ("Uma casa mais saudável.", "Mais dicas no site"))
D["20261207c"] = C("Guia", "GUIA · CRÉDITO", "SEGURO MULTIRRISCOS", "Fonte: Info Imobiliária, «Seguro multirriscos da casa», com ASF e Santander. Informação geral.", [
    [("h", "Seguro multirriscos: é obrigatório?", 76), ("p", "O que a lei obriga e o que o banco exige.", 46)],
    [("card", "POR LEI", "Só o seguro de incêndio, e apenas em prédios em propriedade horizontal. O multirriscos é facultativo.")],
    [("card", "COM CRÉDITO", "O banco exige o multirriscos como condição para aprovar o financiamento.")],
    [("card", "SEGURADORA À ESCOLHA", "Não tens de contratar no banco, desde que a apólice cumpra as coberturas e os capitais que ele definiu. Confirma o efeito no spread.")],
    END("Compara coberturas e franquias."),
])
D["20261207i"] = I("Dado", "O DADO · CONDOMÍNIO", "Fonte: Info Imobiliária, «Obras num apartamento», com Código Civil (art. 1422.º) e DECO PROteste.", [
    ("h", "Fechar a varanda com uma marquise", 70), ("num", "2/3", 150),
    ("pn", "Aprovação em assembleia de dois terços do valor total do prédio.", 44), ("p", "Conta a permilagem das frações, não o número de pessoas.", 38)])
# ================= TER 08/12 =================
D["20261208v1"] = V("Notícia", "O QUE ESTÁ EM VIGOR · ARRENDAR", "Informação geral. Fonte: Decreto-Lei 97/2026 e Código do IRS (art. 72.º).", [
    [("h", "IRS das rendas: quando a taxa é de 10%?", 74)],
    [("card", "RENDA ATÉ 2 300 € POR MÊS", "Habitação: taxa de 10% nas rendas recebidas de 2026 a 2029, salvo taxa mais favorável.")],
    [("card", "ACIMA DE 2 300 €", "Contrato com menos de 5 anos: 25%.")],
    [("card", "CONTRATOS LONGOS", "Habitação permanente: 15%, 10% ou 5%, conforme a duração.")],
    [("pn", "Proposta no OE2027 para revogar os 10%: aprovada na especialidade, sem lei publicada.", 42)],
], ("Confirma o teu contrato.", "Calculadora arrendar ou comprar"))
D["20261208v2"] = V("Pergunta", "PERGUNTA DA SEMANA · CRÉDITO", "Informação geral. Lei n.º 14/2026, de 27 de abril.", [
    [("h", "O banco pode obrigar-me a ter seguro de vida?", 72)],
    [("card", "O QUE PODE EXIGIR", "Só a cobertura de morte. A invalidez pode propor, mas não impor.")],
    [("card", "A SEGURADORA", "Não pode obrigar-te a contratar com a dele. Podes escolher outra que cumpra os requisitos.")],
    [("card", "OUTRAS GARANTIAS", "Por opção tua, pode ser substituído por hipoteca sobre outro imóvel, fiança ou outra garantia prevista na lei.")],
], ("Pede os requisitos por escrito.", "Calculadora de crédito habitação"))
D["20261208v3"] = V("Conta", "A CONTA DA SEMANA · COMPRAR", "Exemplo calculado por nós. Casa de 250 000 € e sinal de 10%.", [
    [("h", "Desistir depois de pagar o sinal", 80), ("p", "CPCV com sinal de 25 000 €.", 46)],
    [("card", "SE DESISTIRES TU", "Perdes o sinal: 25 000 €.")],
    [("card", "SE DESISTIR O VENDEDOR", "Devolve o sinal em dobro: 50 000 €.")],
    [("pn", "Sem outra cláusula, quem cumpriu não tem direito a mais indemnização.", 44)],
], ("Lê o CPCV com atenção.", "CPCV, passo a passo"))
D["20261208c"] = C("Guia", "GUIA · CRÉDITO", "TRANSFERIR O CRÉDITO", "Fonte: Info Imobiliária, «Transferir o crédito habitação para outro banco» (28/11/2026). Informação geral.", [
    [("h", "Transferir o crédito, passo a passo", 76), ("p", "Seis passos, por ordem.", 46)],
    [("card", "1. ANALISA O CRÉDITO", "TAEG, MTIC, spread, prazo e custo dos seguros."), ("card", "2. PEDE SIMULAÇÕES", "A vários bancos. Compara a TAEG e o MTIC, não só a prestação.")],
    [("card", "3. CONFIRMA OS CUSTOS", "Nos dois bancos, e o que o novo assume."), ("card", "4. PEDE NO BANCO NOVO", "Depois da aprovação, o antigo tem 10 dias úteis para enviar os elementos.")],
    [("card", "5. REVÊ OS SEGUROS", "Não és obrigado a contratá-los no banco."), ("card", "6. NOVA ESCRITURA", "O banco novo liquida a dívida e o antigo emite o distrate.")],
    END("Faz a conta do ponto de equilíbrio."),
])
D["20261208i"] = I("Dado", "O DADO · ARRENDAR", "Fonte: Info Imobiliária, «Caução do arrendamento» (27/11/2026), artigo 1076.º do Código Civil.", [
    ("h", "Caução máxima no arrendamento", 74), ("num", "2 rendas", 120),
    ("pn", "Em vigor desde 1 de janeiro de 2023.", 44), ("p", "É devolvida no fim do contrato, descontado apenas o que for devido.", 38)])
# ================= QUA 09/12 =================
D["20261209v1"] = V("Conta", "A CONTA DA SEMANA · CASA", "Exemplo calculado por nós. Custo de reconstrução de 150 000 € e danos de 30 000 €.", [
    [("h", "Capital do seguro abaixo do custo: quem paga a diferença?", 66)],
    [("card", "CAPITAL DE 120 000 €", "É 80% do custo. A seguradora paga 24 000 € e ficam 6 000 € a teu cargo.")],
    [("card", "CAPITAL DE 150 000 €", "Igual ao custo de reconstrução: pagam-se os 30 000 €.")],
    [("card", "CAPITAL DE 200 000 €", "Também só 30 000 €. Pagas um prémio maior para receber o mesmo.")],
    [("pn", "Segura pelo custo de reconstrução, sem o terreno. Não é o preço de compra.", 42)],
], ("Revê o capital todos os anos.", "Mais dicas no site"))
D["20261209v2"] = V("Checklist", "CHECKLIST · OBRAS", "Informação geral. Lê o regulamento do condomínio e confirma na câmara municipal.", [
    [("h", "Obras no apartamento: o que não pede autorização", 70)],
    [("chk", "Pintar e mudar o pavimento"), ("chk", "Renovar cozinha e casa de banho"), ("chk", "Trocar louças e portas interiores")],
    [("card", "DIVISÓRIA NÃO ESTRUTURAL", "Em regra, sem autorização, mas só depois de um técnico confirmar.")],
    [("card", "HORÁRIOS", "Obras ruidosas só em dias úteis, entre as 8h e as 20h.")],
], ("Avisa os vizinhos antes de começar.", "Obras em casa"))
D["20261209v3"] = V("Conta", "A CONTA DA SEMANA · CRÉDITO", "Exemplo calculado por nós. Dívida de 120 000 €.", [
    [("h", "Transferir o crédito: o que custa a comissão?", 70)],
    [("card", "TAXA VARIÁVEL", "Até 0,5% do capital: 600 €.")],
    [("card", "TAXA FIXA", "Até 2%: 2 400 €.")],
    [("card", "O BANCO NOVO", "Pode assumir parte dos custos: dossiê, avaliação e escritura. Pede a lista por escrito.")],
    [("pn", "Regime de 2026. O OE2027 prevê suspender a comissão na taxa variável, mas ainda não é lei.", 42)],
], ("Pede propostas a três bancos.", "Calculadora de crédito habitação"))
D["20261209c"] = C("Guia", "GUIA · CASA E VIDA", "HUMIDADE EM CASA", "Fonte: Info Imobiliária, «Humidade e bolor em casa», com Santander e Generali Tranquilidade.", [
    [("h", "Humidade em casa: de onde vem?", 76), ("p", "Três tipos, três soluções.", 46)],
    [("card", "CONDENSAÇÃO", "Vapor de água que se condensa em superfícies frias. É o tipo mais comum.")],
    [("card", "ASCENDENTE", "A água sobe do solo pelas paredes. Deixa manchas, tinta a empolar e salitre.")],
    [("card", "INFILTRAÇÃO", "A água entra por paredes, telhados, terraços, fissuras ou canos danificados.")],
    END("Guarda este carrossel."),
])
D["20261209i"] = I("Dado", "O DADO · ARRENDAR", "Fonte: Info Imobiliária, «IRS das rendas em 2026» (29/11/2026), Decreto-Lei n.º 97/2026.", [
    ("h", "Limite da renda moderada", 80), ("num", "2 300 €", 130),
    ("pn", "É 2,5 vezes o salário mínimo de 2026, de 920 €.", 44), ("p", "O contrato tem de ser só para habitação. Conta tudo o que o inquilino paga pela casa.", 36)])
# ================= QUI 10/12 =================
D["20261210v1"] = V("Conta", "A CONTA DA SEMANA · CRÉDITO", f"Exemplo calculado por nós. 150 000 €, 30 anos. Os 25 € de diferença do seguro são hipotéticos.", [
    [("h", "Seguro de vida dentro ou fora do banco?", 72), ("p", "Crédito de 150 000 €, 30 anos.", 44)],
    [("card", "COM O SEGURO DO BANCO", "Taxa de 4,0%: prestação de 716,12 €.")],
    [("card", "COM SEGURO EXTERNO", f"Spread 0,10 pontos mais alto: 724,80 €. São {DIF} € a mais por mês, cerca de 104 € por ano.")],
    [("card", "SE O SEGURO FOR 25 € MAIS BARATO", "Poupas 300 € por ano, 9 000 € em 30 anos. Mais do que custa o spread.")],
    [("pn", "Pede propostas reais, com as mesmas coberturas.", 44)],
], ("Faz a conta antes de decidir.", "Calculadora de crédito habitação"))
D["20261210v2"] = V("Conta", "A CONTA DA SEMANA · ARRENDAR", "Exemplo calculado por nós. Descontos só se documentados.", [
    [("h", "Caução: o que pode o senhorio reter?", 76), ("p", "Renda de 750 € e caução de 1 500 €.", 44)],
    [("card", "OS DESCONTOS", "140 € de uma reparação, 190 € de contas por pagar e 52 € de uma chave perdida: 382 €.")],
    [("card", "A DEVOLUÇÃO", "1 118 €, se os descontos forem devidos e estiverem provados.")],
    [("pn", "O desgaste normal de quem vive na casa não conta como dano.", 44)],
], ("Fotografa a casa à entrada e à saída.", "Arrendar ou comprar"))
D["20261210v3"] = V("Checklist", "ERRO COMUM · CASA E VIDA", "Informação geral. Para impermeabilização ou isolamento, consulta um especialista.", [
    [("h", "Erro comum: limpar o bolor e achar que acabou", 70)],
    [("card", "LIMPAR", "Resolve o sintoma, não a causa. Se voltar, procura a origem.")],
    [("chk", "Condensação e pouca ventilação"), ("chk", "Canos com fugas"), ("chk", "Caleiras entupidas e vedantes gastos")],
    [("card", "CHAMA UM ESPECIALISTA", "Se há fissuras e a humidade persiste, ou antes de impermeabilizar.")],
], ("Resolve a causa.", "Mais dicas no site"))
D["20261210c"] = C("Guia", "GUIA · COMPRAR", "O SINAL NO CPCV", "Fonte: Info Imobiliária, «Posso desistir da compra de casa depois de pagar o sinal?» e Portal da Literacia Financeira. Informação geral.", [
    [("h", "Sinal no CPCV: o que acontece a cada parte", 72), ("p", "Quem falha, e as consequências.", 46)],
    [("card", "O COMPRADOR DESISTE", "Perde o sinal.")],
    [("card", "O VENDEDOR DESISTE", "Devolve o sinal em dobro. Se já tinhas as chaves, podes exigir a diferença entre o valor atual da casa e o preço combinado, mais o sinal.")],
    [("card", "O BANCO RECUSA O CRÉDITO", "Com cláusula de financiamento, o contrato caduca e o sinal é devolvido. Sem ela, a recusa não serve de desculpa.")],
    END("Lê o CPCV antes de assinar."),
])
D["20261210i"] = I("Dado", "O DADO · SEGUROS", "Fonte: Info Imobiliária, «Seguro multirriscos da casa» (25/11/2026).", [
    ("h", "Comunicar um sinistro à seguradora", 70), ("num", "8 dias", 130),
    ("pn", "Por escrito e o mais depressa possível, nunca depois de oito dias.", 44), ("p", "Conta a partir da ocorrência ou do momento em que soubeste.", 38)])
# ================= SEX 11/12 =================
D["20261211v1"] = V("Conta", "A CONTA DA SEMANA · ARRENDAR", "Exemplo calculado por nós. Despesas pagas e comprovadas com fatura.", [
    [("h", "Rendas no IRS: o que podes abater?", 76), ("p", "T2 arrendado por 900 € por mês.", 44)],
    [("card", "AS RENDAS", "10 800 € no ano. Despesas: IMI de 420 €, condomínio de 600 € e obras de 1 000 €.")],
    [("card", "O RENDIMENTO LÍQUIDO", "10 800 € menos 2 020 € de despesas: 8 780 €.")],
    [("card", "NÃO PODES ABATER", "Juros do crédito, depreciações e despesas com mobiliário e eletrodomésticos.")],
], ("Guarda todas as faturas.", "Calculadora arrendar ou comprar"))
D["20261211v2"] = V("Conta", "A CONTA DA SEMANA · CRÉDITO", "Exemplo calculado por nós. Dívida de 120 000 €, 25 anos, taxa constante.", [
    [("h", "Transferir o crédito: em quanto tempo compensa?", 72), ("p", "De 4,0% para 3,2% de TAN.", 44)],
    [("card", "A PRESTAÇÃO", "Desce de 633,40 € para 581,61 €: menos 51,79 € por mês.")],
    [("card", "TAXA VARIÁVEL", "Só a comissão de 0,5%: 600 €, recuperados em cerca de 11,6 meses.")],
    [("card", "TAXA FIXA", "Só a comissão de 2%: 2 400 €, recuperados em cerca de 46,3 meses.")],
    [("pn", "A taxa nunca é constante. Usa isto como ordem de grandeza.", 44)],
], ("Faz a conta com os teus números.", "Calculadora de crédito habitação"))
D["20261211v3"] = V("Conta", "A CONTA DA SEMANA · CONDOMÍNIO", "Exemplo calculado por nós. Prédio de seis frações, 1000 de permilagem.", [
    [("h", "Marquise: como se contam os dois terços?", 74)],
    [("card", "OS DOIS TERÇOS", "Precisas de pelo menos 667 votos de permilagem a favor.")],
    [("card", "AS 3 MAIORES FRAÇÕES", "250 + 200 + 150 = 600. É metade dos condóminos, mas só 60%. Não chega.")],
    [("card", "COM UMA QUARTA DE 150", "750, ou 75%. A obra fica aprovada.")],
    [("pn", "Conta os votos pela permilagem da certidão permanente.", 44)],
], ("Conta antes de pedir a votação.", "Certidão permanente"))
D["20261211c"] = C("Guia", "GUIA · CRÉDITO", "SEGURO DE VIDA", "Fonte: Info Imobiliária, «Seguro de vida do crédito habitação» (24/11/2026). Informação geral.", [
    [("h", "Seguro de vida do crédito: que cobertura?", 74), ("p", "Morte, ITP ou IAD.", 46)],
    [("card", "MORTE", "É a base e a única que o banco pode exigir. Paga o capital em dívida se morrer um dos titulares.")],
    [("card", "ITP", "Invalidez total e permanente: a incapacidade que te impede de exercer a tua profissão. Custa mais.")],
    [("card", "IAD", "Invalidez absoluta e definitiva: só em situações extremas e é difícil de acionar.")],
    END("Compara propostas reais."),
])
D["20261211i"] = I("Dado", "O DADO · COMPRAR", "Fonte: Info Imobiliária, «Posso desistir da compra de casa depois de pagar o sinal?» (6/11/2026).", [
    ("h", "Quanto costuma ser o sinal?", 78), ("num", "10% a 20%", 120),
    ("pn", "A lei não fixa o valor. Na prática, anda entre 10% e 20% do preço.", 44), ("p", "Tudo o que o comprador entrega ao assinar presume-se sinal, salvo outra indicação no contrato.", 36)])
# ================= SÁB 12/12 =================
D["20261212v1"] = V("Glossário", "GLOSSÁRIO · SEGUROS", "Informação geral. Confirma as coberturas e as franquias na tua apólice.", [
    [("h", "Multirriscos: o que cobre?", 90), ("p", "Edifício e recheio, em separado.", 46)],
    [("card", "EDIFÍCIO", "Paredes, telhado, portas, janelas e instalações fixas.")],
    [("card", "RECHEIO", "Móveis, eletrodomésticos, roupa, livros e quadros.")],
    [("card", "HABITUALMENTE", "Incêndio, fenómenos da natureza, sismos, danos por água, riscos elétricos e roubo.")],
    [("pn", "Confirma na apólice a franquia de cada cobertura, sobretudo no risco sísmico.", 42)],
], ("Compara coberturas e exclusões.", "Mais dicas no site"))
D["20261212v2"] = V("Conta", "A CONTA DA SEMANA · ARRENDAR", "Exemplo calculado por nós. T2 de 900 €, rendimento líquido de 8 780 €.", [
    [("h", "IRS das rendas: quanto muda a taxa?", 76)],
    [("card", "RENDA MODERADA: 10%", "878 € de imposto no ano.")],
    [("card", "CONTRATO CURTO, TAXA DE 25%", "2 195 €. Mais 1 317 € do que a 10%.")],
    [("card", "CONTRATO DE 5 A 10 ANOS: 15%", "1 317 €.")],
    [("card", "CONTRATO DE 20 ANOS OU MAIS: 5%", "439 €.")],
], ("Confirma o teu contrato.", "Calculadora arrendar ou comprar"))
D["20261212v3"] = V("Glossário", "GLOSSÁRIO · ARRENDAR", "Informação geral. Artigo 1076.º do Código Civil.", [
    [("h", "Caução, renda antecipada e fiança", 74), ("p", "Não são a mesma coisa.", 46)],
    [("card", "CAUÇÃO", "Garantia com limite de 2 rendas. Devolve-se no fim, descontado o que for devido.")],
    [("card", "RENDA ANTECIPADA", "Até 2 meses. Não se devolve: abate-se nas rendas desses meses.")],
    [("card", "FIANÇA", "Um terceiro responde pelas dívidas do inquilino. Só paga se houver dívida.")],
], ("Soma tudo antes de assinar.", "Arrendar ou comprar"))
D["20261212c"] = C("Guia", "GUIA · OBRAS", "OBRAS NO APARTAMENTO", "Fonte: Info Imobiliária, «Obras num apartamento» (23/11/2026), com DECO PROteste e Código Civil. Informação geral.", [
    [("h", "Obras no apartamento: 3 perguntas", 76), ("p", "Faz antes de contratar o empreiteiro.", 46)],
    [("card", "1. VÊ-SE DA RUA?", "Altera o que se vê do exterior do prédio? Marquise, janelas visíveis e fachada pedem aprovação por dois terços do valor total."), ("card", "2. É ESTRUTURA?", "Paredes estruturais, lajes, colunas ou canalizações gerais: não mexas sem acordo.")],
    [("card", "3. PARTES COMUNS?", "Ocupa ou altera patamar, telhado ou fachada? Precisa de aprovação em assembleia."), ("card", "SE SIM A UMA", "Não comeces antes de teres a aprovação em ata.")],
    [("card", "RUÍDO", "Dias úteis, das 8h às 20h. Fins de semana e feriados só com licença especial da câmara."), ("card", "A CÂMARA", "Confirma no teu município se precisas de comunicação prévia ou licença.")],
    END("Guarda este carrossel."),
])
D["20261212i"] = I("Dado", "O DADO · CASA E VIDA", "Fonte: Santander e Generali Tranquilidade, via Info Imobiliária.", [
    ("h", "Humidade ideal dentro de casa", 78), ("num", "40% a 60%", 120),
    ("pn", "Abaixo de 40% o ar fica seco. Acima de 60% é mais fácil crescerem fungos.", 44), ("p", "Podes medir com um higrómetro, a partir de cerca de 10 €.", 38)])
# ================= DOM 13/12 =================
D["20261213v1"] = V("Pergunta", "PERGUNTA DA SEMANA · CRÉDITO", "Informação geral. Lei n.º 14/2026 e Lei n.º 75/2021.", [
    [("h", "Seguro do crédito: tenho de declarar uma doença que já superei?", 64)],
    [("card", "DEPENDE DO PRAZO", "10 anos após o fim do tratamento, ou 5 anos se a doença foi antes dos 21 anos.")],
    [("card", "SITUAÇÕES MITIGADAS", "2 anos de tratamento contínuo e eficaz.")],
    [("card", "DENTRO DO PRAZO", "Não declaras e a seguradora não pode agravar o prémio nem excluir coberturas.")],
    [("pn", "É o direito ao esquecimento. Uma doença atual continua a ter de ser declarada.", 42)],
], ("Confirma o teu caso.", "Calculadora de crédito habitação"))
D["20261213v2"] = V("Checklist", "CHECKLIST · COMPRAR", "Informação geral. Confirma com um advogado ou solicitador.", [
    [("h", "CPCV: quando nem chega a valer", 84)],
    [("chk", "Tem de ser escrito"), ("chk", "Assinado pelas duas partes"), ("chk", "Com reconhecimento presencial das assinaturas")],
    [("card", "A LICENÇA", "Quem reconhece as assinaturas tem de certificar a licença de utilização ou de construção.")],
    [("card", "SEM ESTA FORMA", "O contrato é inválido, e uma cláusula que dispense o reconhecimento não o salva.")],
], ("Confirma a forma antes de pagar o sinal.", "CPCV, passo a passo"))
D["20261213v3"] = V("Notícia", "O QUE MUDA · CRÉDITO", "Fonte: Info Imobiliária (28/11/2026), simula.pt e ECO (18/11/2026).", [
    [("h", "Transferir o crédito já, ou esperar pelo OE2027?", 70)],
    [("card", "O ORÇAMENTO", "Foi aprovado a 24 de novembro. Prevê suspender a comissão de reembolso na taxa variável até 31 de dezembro de 2027.")],
    [("card", "AINDA NÃO É LEI", "Falta a promulgação e a publicação, e só aí se conhece a redação final.")],
    [("card", "NA TAXA FIXA", "Nada muda: a comissão mantém-se.")],
    [("pn", "Com taxa variável e sem pressa, acompanha a publicação antes de decidir.", 44)],
], ("Faz a conta com os teus números.", "Calculadora de crédito habitação"))
D["20261213c"] = C("Guia", "GUIA · ARRENDAR", "IRS DAS RENDAS", "Fonte: Info Imobiliária, «IRS das rendas em 2026» (29/11/2026), com Código do IRS e Portal das Finanças. Informação geral.", [
    [("h", "IRS das rendas: que taxa se aplica?", 76), ("p", "Depende do uso, da renda e da duração.", 46)],
    [("card", "ATÉ 2 300 € POR MÊS", "Habitação: 10% nas rendas recebidas até 31/12/2029, salvo taxa mais favorável.")],
    [("card", "CONTRATOS LONGOS", "Habitação permanente: 15% (5 a 10 anos), 10% (10 a 20) e 5% (20 ou mais).")],
    [("card", "NÃO HABITACIONAL", "Comércio e serviços: 28%.")],
    END("Compensa englobar? Em regra, não."),
])
D["20261213i"] = I("Dado", "O DADO · CRÉDITO", "Fonte: Info Imobiliária, «Transferir o crédito habitação para outro banco» (28/11/2026).", [
    ("h", "Transferir o crédito: o banco antigo envia os elementos em", 62), ("num", "10 dias úteis", 110),
    ("pn", "Depois de o banco novo aprovar o pedido.", 44), ("p", "Capital em dívida e tempo de contrato já decorrido.", 38)])

# ---------- legendas ----------
LEG = "Informação geral. Confirma com um advogado ou solicitador."
def cap(lines, fonte, tags, leg=True):
    t = "\n".join(lines) + "\n\ninfoimobiliaria.com\n(Link também na bio.)\n\nFonte: " + fonte
    if leg: t += "\n" + LEG
    return t + "\n\nInfo Imobiliária, by OMNI\n\n" + " ".join("#" + x for x in tags)
M = {}
def m(k, assunto, titulo, lines, fonte, tags, leg=True): M[k] = dict(assunto=assunto, titulo=titulo, legenda=cap(lines, fonte, tags, leg), fonte=fonte)
ART_T = "Info Imobiliária, «Transferir o crédito habitação para outro banco: quanto custa e quando compensa» (28/11/2026)"
ART_R = "Info Imobiliária, «IRS das rendas em 2026: quanto paga o senhorio e quando a taxa é de 10%» (29/11/2026)"
ART_K = "Info Imobiliária, «Caução do arrendamento: quanto podes pedir e quando é devolvida» (27/11/2026)"
ART_M = "Info Imobiliária, «Seguro multirriscos da casa: o que cobre e que capital seguro escolher» (25/11/2026)"
ART_S = "Info Imobiliária, «Seguro de vida do crédito habitação: é obrigatório e posso mudar?» (24/11/2026)"
ART_O = "Info Imobiliária, «Obras num apartamento: precisas de autorização do condomínio?» (23/11/2026)"
ART_D = "Info Imobiliária, «Posso desistir da compra de casa depois de pagar o sinal?» (6/11/2026), com Portal da Literacia Financeira"
ART_H = "Info Imobiliária, «Humidade e bolor em casa: como evitar e quando pedir ajuda» (5/11/2026), com Santander e Generali Tranquilidade"
m("20261207v1", "Transferir o crédito: posso a qualquer momento?", "Posso transferir o crédito habitação para outro banco?",
  ["Posso transferir o crédito habitação para outro banco?", "Sim, a qualquer momento e sem período de fidelização, se não estiveres em incumprimento.", "O banco novo analisa-te como cliente novo: rendimentos, avaliação da casa e limites do Banco de Portugal.", "O banco atual não pode recusar o pedido, salvo incumprimento.", "Antes de mudar, tenta renegociar o spread com o teu banco."],
  ART_T + ", com Santander e Doutor Finanças.", ["créditohabitação", "transferirdebanco", "spread", "imobiliário", "infoimobiliária"])
m("20261207v2", "Caução e rendas antecipadas à entrada", "Caução e rendas antecipadas: quanto pagas à entrada?",
  ["Caução e rendas antecipadas: quanto pagas à entrada?", "Renda de 800 € por mês (exemplo).", "Caução: até 2 rendas, ou seja, 1 600 €.", "Rendas antecipadas: até 2 meses, mais 1 600 €.", "À cabeça, 3 200 €, antes de contar com a renda do mês de entrada.", "É o que diz o artigo 1076.º do Código Civil."],
  ART_K + ". Exemplo calculado por nós.", ["arrendamento", "caução", "inquilinos", "imobiliário", "infoimobiliária"])
m("20261207v3", "Bolor e vidros embaciados: começa por aqui", "Bolor e vidros embaciados? Começa por aqui",
  ["Bolor e vidros embaciados? Começa por aqui.", "Ventila todos os dias.", "Usa os extratores na cozinha e na casa de banho.", "Tapa os tachos ao cozinhar e evita secar roupa dentro de casa.", "Aquece a casa de forma regular.", "A humidade relativa ideal anda entre 40% e 60%."],
  ART_H + ".", ["humidade", "bolor", "casaevida", "dicasdecasa", "infoimobiliária"], leg=False)
m("20261207c", "Multirriscos: é obrigatório?", None,
  ["Seguro multirriscos: é obrigatório?", "Por lei, só o seguro de incêndio, e apenas em prédios em propriedade horizontal.", "Com crédito à habitação, o banco exige o multirriscos como condição.", "Podes escolher outra seguradora, desde que a apólice cumpra as coberturas e os capitais exigidos.", "Confirma antes se o spread sobe.", "Guarda este carrossel."],
  ART_M + ", com ASF e Santander.", ["seguros", "multirriscos", "créditohabitação", "imobiliário", "infoimobiliária"])
m("20261207i", "Marquise: aprovação de dois terços", None,
  ["2/3.", "Fechar a varanda com uma marquise exige aprovação em assembleia de dois terços do valor total do prédio.", "Conta a permilagem das frações, não o número de pessoas.", "Em regra, precisa também de controlo prévio da câmara municipal."],
  ART_O + ", com Código Civil (art. 1422.º) e DECO PROteste.", ["condomínio", "obras", "marquise", "imobiliário", "infoimobiliária"])
m("20261208v1", "IRS das rendas: quando a taxa é de 10%", "IRS das rendas: quando a taxa é de 10%?",
  ["IRS das rendas: quando a taxa é de 10%?", "Habitação, com renda até 2 300 € por mês: 10% nas rendas recebidas de 2026 a 2029, salvo taxa mais favorável.", "Acima desse valor, com contrato de menos de 5 anos: 25%.", "Contratos longos de habitação permanente: 15%, 10% ou 5%.", "Está em discussão no OE2027 uma proposta para revogar os 10%, ainda sem lei publicada."],
  ART_R + ", com Decreto-Lei n.º 97/2026 e Código do IRS (art. 72.º).", ["IRS", "arrendamento", "senhorios", "imobiliário", "infoimobiliária"])
m("20261208v2", "Seguro de vida: o banco só pode exigir morte", "O banco pode obrigar-me a ter seguro de vida no crédito?",
  ["O banco pode obrigar-me a ter seguro de vida?", "Só pode exigir a cobertura de morte. A invalidez pode propor, mas não impor.", "Não pode obrigar-te a contratar com a seguradora dele.", "Por opção tua, pode ser substituído por hipoteca sobre outro imóvel, fiança ou outra garantia prevista na lei.", "Desde a Lei n.º 14/2026, de 27 de abril."],
  ART_S + ", com Lei n.º 14/2026 e Portal do Cliente Bancário.", ["seguro", "créditohabitação", "banco", "imobiliário", "infoimobiliária"])
m("20261208v3", "Desistir depois do sinal: perdes ou devolve em dobro", "Posso desistir da compra depois de pagar o sinal?",
  ["Posso desistir da compra depois de pagar o sinal?", "Podes, mas não sem consequências.", "Exemplo: casa de 250 000 € e sinal de 10%, ou 25 000 €.", "Se desistires tu, perdes os 25 000 €.", "Se desistir o vendedor, devolve o sinal em dobro: 50 000 €."],
  ART_D + ". Exemplo calculado por nós.", ["CPCV", "sinal", "comprarcasa", "imobiliário", "infoimobiliária"])
m("20261208c", "Transferir o crédito, passo a passo", None,
  ["Transferir o crédito habitação, passo a passo.", "1. Analisa o crédito atual: TAEG, MTIC, spread, prazo e seguros.", "2. Pede simulações a vários bancos e compara a TAEG e o MTIC.", "3. Confirma os custos nos dois bancos.", "4. Pede no banco novo: depois da aprovação, o antigo tem 10 dias úteis para enviar os elementos.", "5. Revê os seguros. 6. Assina a nova escritura.", "Guarda este carrossel."],
  ART_T + ".", ["créditohabitação", "transferirdebanco", "banco", "imobiliário", "infoimobiliária"])
m("20261208i", "Caução: máximo de 2 rendas", None,
  ["2 rendas.", "É o máximo da caução num arrendamento de casa, segundo o artigo 1076.º do Código Civil.", "Em vigor desde 1 de janeiro de 2023.", "É devolvida no fim do contrato, descontado apenas o que for devido."],
  ART_K + ".", ["arrendamento", "caução", "inquilinos", "imobiliário", "infoimobiliária"])
m("20261209v1", "Capital do seguro abaixo do custo de reconstrução", "Seguro da casa: o capital abaixo do custo de reconstrução",
  ["Capital do seguro abaixo do custo: quem paga a diferença?", "Exemplo: custo de reconstrução de 150 000 € e danos de 30 000 €.", "Capital de 120 000 €: a seguradora paga 24 000 € e ficam 6 000 € a teu cargo.", "Capital de 150 000 € ou de 200 000 €: pagam-se os 30 000 €.", "Segura pelo custo de reconstrução, sem o terreno. Não é o preço de compra."],
  ART_M + ". Exemplo calculado por nós.", ["seguros", "multirriscos", "casaevida", "imobiliário", "infoimobiliária"], leg=False)
m("20261209v2", "Obras no apartamento: o que não pede autorização", "Obras no apartamento: o que não pede autorização do condomínio",
  ["Obras no apartamento: o que não pede autorização do condomínio?", "Pintar, mudar o pavimento e renovar a cozinha e a casa de banho.", "Trocar louças e portas interiores.", "Derrubar uma divisória não estrutural, só depois de um técnico confirmar.", "Obras ruidosas: dias úteis, entre as 8h e as 20h.", "Lê o regulamento do condomínio antes de começar."],
  ART_O + ", com DECO PROteste.", ["obras", "condomínio", "apartamento", "imobiliário", "infoimobiliária"], leg=False)
m("20261209v3", "Transferir o crédito: o que custa a comissão", "Transferir o crédito habitação: quanto custa a comissão?",
  ["Transferir o crédito: o que custa a comissão?", "Dívida de 120 000 €.", "Taxa variável: até 0,5%, ou 600 €.", "Taxa fixa: até 2%, ou 2 400 €.", "O banco novo pode assumir dossiê, avaliação e escritura. Pede a lista por escrito.", "É o regime de 2026. O OE2027 prevê suspender a comissão na taxa variável, mas ainda não é lei."],
  ART_T + ". Exemplo calculado por nós.", ["créditohabitação", "transferirdebanco", "comissão", "imobiliário", "infoimobiliária"])
m("20261209c", "Humidade em casa: de onde vem", None,
  ["Humidade em casa: de onde vem?", "Condensação: vapor de água que se condensa em superfícies frias. É o tipo mais comum.", "Ascendente: a água sobe do solo pelas paredes.", "Infiltração: a água entra por paredes, telhados, terraços, fissuras ou canos.", "Guarda este carrossel."],
  ART_H + ".", ["humidade", "casaevida", "dicasdecasa", "imobiliário", "infoimobiliária"], leg=False)
m("20261209i", "Renda moderada: limite de 2 300 €", None,
  ["2 300 €.", "É o limite da renda moderada para a taxa de 10% no IRS das rendas.", "Corresponde a 2,5 vezes o salário mínimo de 2026, que é de 920 €.", "O contrato tem de ser só para habitação."],
  ART_R + ", com Decreto-Lei n.º 97/2026.", ["IRS", "arrendamento", "senhorios", "imobiliário", "infoimobiliária"])
m("20261210v1", "Seguro de vida dentro ou fora do banco", "Seguro de vida do crédito: dentro ou fora do banco?",
  ["Seguro de vida dentro ou fora do banco?", "Crédito de 150 000 €, 30 anos.", "Com o seguro do banco, a 4,0%: 716,12 € por mês.", f"Com seguro externo e um spread 0,10 pontos mais alto: 724,80 €, ou {DIF} € a mais.", "Se o seguro externo for 25 € mais barato (hipótese), poupas 300 € por ano e 9 000 € em 30 anos.", "Pede propostas reais, com as mesmas coberturas e o mesmo capital."],
  ART_S + ". Exemplo calculado por nós.", ["seguro", "créditohabitação", "spread", "imobiliário", "infoimobiliária"])
m("20261210v2", "Caução: o que o senhorio pode reter", "Caução do arrendamento: o que pode o senhorio reter?",
  ["Caução: o que pode o senhorio reter?", "Renda de 750 € e caução de 1 500 € (exemplo).", "Descontos: 140 € de uma reparação, 190 € de contas por pagar e 52 € de uma chave perdida, ou 382 €.", "A devolução é de 1 118 €, se os descontos forem devidos e estiverem provados.", "O desgaste normal de quem vive na casa não conta como dano."],
  ART_K + ". Exemplo calculado por nós.", ["arrendamento", "caução", "inquilinos", "imobiliário", "infoimobiliária"])
m("20261210v3", "Erro comum: limpar o bolor e achar que acabou", "Erro comum: limpar o bolor e achar que o problema acabou",
  ["Erro comum: limpar o bolor e achar que o problema acabou.", "Limpar resolve o sintoma, não a causa.", "Procura a origem: condensação, canos com fugas, caleiras entupidas, vedantes gastos.", "Se há fissuras e a humidade persiste, chama um especialista.", "Faz isto antes de impermeabilizar. Pode ser uma obra cara."],
  ART_H + ".", ["humidade", "bolor", "casaevida", "dicasdecasa", "infoimobiliária"], leg=False)
m("20261210c", "Sinal no CPCV: o que acontece a cada parte", None,
  ["Sinal no CPCV: o que acontece a cada parte?", "O comprador desiste: perde o sinal.", "O vendedor desiste: devolve o sinal em dobro.", "O banco recusa o crédito: o sinal só volta se o CPCV tiver cláusula de financiamento.", "Guarda este carrossel."],
  ART_D + ".", ["CPCV", "sinal", "comprarcasa", "imobiliário", "infoimobiliária"])
m("20261210i", "Sinistro: comunicar em 8 dias", None,
  ["8 dias.", "É o prazo máximo para comunicar um sinistro por escrito à seguradora.", "Conta a partir da ocorrência ou do momento em que soubeste.", "Guarda faturas e fotografias dos bens."],
  ART_M + ".", ["seguros", "multirriscos", "casaevida", "imobiliário", "infoimobiliária"], leg=False)
m("20261211v1", "Rendas no IRS: o que podes abater", "Rendas no IRS: que despesas podes abater?",
  ["Rendas no IRS: o que podes abater?", "T2 arrendado por 900 € por mês, ou 10 800 € no ano (exemplo).", "Despesas: IMI de 420 €, condomínio de 600 € e obras de 1 000 €, ou 2 020 €.", "Rendimento líquido: 8 780 €.", "Não podes abater juros do crédito, depreciações nem mobiliário e eletrodomésticos."],
  ART_R + ". Exemplo calculado por nós.", ["IRS", "arrendamento", "senhorios", "imobiliário", "infoimobiliária"])
m("20261211v2", "Transferir o crédito: em quanto tempo compensa", "Transferir o crédito: em quantos meses compensa?",
  ["Transferir o crédito: em quanto tempo compensa?", "Dívida de 120 000 €, 25 anos, de 4,0% para 3,2% de TAN (exemplo).", "A prestação desce de 633,40 € para 581,61 €, ou 51,79 € por mês.", "Só com a comissão de 0,5% (600 €): cerca de 11,6 meses.", "Só com a comissão de 2% (2 400 €): cerca de 46,3 meses.", "A taxa nunca é constante: usa isto como ordem de grandeza."],
  ART_T + ". Exemplo calculado por nós.", ["créditohabitação", "transferirdebanco", "prestação", "imobiliário", "infoimobiliária"])
m("20261211v3", "Marquise: como se contam os dois terços", "Marquise: como se contam os dois terços na assembleia?",
  ["Marquise: como se contam os dois terços?", "Prédio de seis frações com 1000 de permilagem (exemplo).", "Precisas de pelo menos 667 votos de permilagem a favor.", "As três maiores frações (250 + 200 + 150) somam 600: 60%. Não chega.", "Com uma quarta de 150, são 750 e a obra fica aprovada."],
  ART_O + ". Exemplo calculado por nós.", ["condomínio", "marquise", "obras", "imobiliário", "infoimobiliária"])
m("20261211c", "Seguro de vida do crédito: que cobertura", None,
  ["Seguro de vida do crédito: que cobertura escolher?", "Morte: a base e a única que o banco pode exigir.", "ITP, invalidez total e permanente: custa mais, mas é a invalidez que faz sentido contratar.", "IAD, invalidez absoluta e definitiva: só paga em situações extremas.", "Guarda este carrossel."],
  ART_S + ".", ["seguro", "créditohabitação", "imobiliário", "casa", "infoimobiliária"])
m("20261211i", "Sinal: de 10% a 20%", None,
  ["10% a 20%.", "É quanto costuma ser o sinal, na prática. A lei não fixa o valor.", "Tudo o que o comprador entrega ao assinar presume-se sinal, salvo outra indicação no contrato."],
  ART_D + ".", ["CPCV", "sinal", "comprarcasa", "imobiliário", "infoimobiliária"])
m("20261212v1", "Multirriscos: o que cobre", "Seguro multirriscos da casa: o que cobre?",
  ["Multirriscos: o que cobre?", "Edifício: paredes, telhado, portas, janelas e instalações fixas.", "Recheio: móveis, eletrodomésticos, roupa, livros e quadros.", "Habitualmente: incêndio, fenómenos da natureza, sismos, danos por água, riscos elétricos e roubo.", "Confirma na apólice a franquia de cada cobertura."],
  ART_M + ".", ["seguros", "multirriscos", "casaevida", "imobiliário", "infoimobiliária"], leg=False)
m("20261212v2", "IRS das rendas: o efeito da taxa", "IRS das rendas: quanto muda a taxa no imposto?",
  ["IRS das rendas: quanto muda a taxa?", "T2 de 900 € por mês, rendimento líquido de 8 780 € (exemplo).", "A 10%: 878 € de imposto.", "A 25%: 2 195 €, mais 1 317 €.", "Contrato de 5 a 10 anos (15%): 1 317 €. De 20 anos ou mais (5%): 439 €."],
  ART_R + ". Exemplo calculado por nós.", ["IRS", "arrendamento", "senhorios", "imobiliário", "infoimobiliária"])
m("20261212v3", "Caução, renda antecipada e fiança", "Caução, renda antecipada e fiança: as diferenças",
  ["Caução, renda antecipada e fiança: não são a mesma coisa.", "Caução: garantia de até 2 rendas, devolvida no fim, descontado o que for devido.", "Renda antecipada: até 2 meses, que se abatem nas rendas desses meses.", "Fiança: um terceiro responde pelas dívidas do inquilino.", "Soma tudo antes de assinar."],
  ART_K + ".", ["arrendamento", "caução", "fiança", "imobiliário", "infoimobiliária"])
m("20261212c", "Obras no apartamento: 3 perguntas", None,
  ["Obras no apartamento: 3 perguntas antes de contratar.", "Vê-se da rua? Marquise, janelas visíveis e fachada pedem aprovação por dois terços do valor total.", "Mexe na estrutura? Não sem acordo.", "Ocupa partes comuns? Precisa de aprovação em assembleia.", "Ruído: dias úteis, das 8h às 20h.", "Guarda este carrossel."],
  ART_O + ".", ["obras", "condomínio", "apartamento", "imobiliário", "infoimobiliária"])
m("20261212i", "Humidade ideal: 40% a 60%", None,
  ["Humidade ideal dentro de casa: 40% a 60%.", "Abaixo de 40% o ar fica seco.", "Acima de 60% é mais fácil crescerem fungos.", "Podes medir com um higrómetro."],
  ART_H + ".", ["humidade", "casaevida", "dicasdecasa", "imobiliário", "infoimobiliária"], leg=False)
m("20261213v1", "Seguro do crédito: direito ao esquecimento", "Seguro do crédito habitação: direito ao esquecimento",
  ["Seguro do crédito: tenho de declarar uma doença que já superei?", "Em regra, não, passados 10 anos do fim do tratamento, ou 5 anos se a doença foi antes dos 21 anos.", "Em situações mitigadas, 2 anos de tratamento contínuo e eficaz.", "Dentro do prazo, a seguradora não pode agravar o prémio nem excluir coberturas.", "Uma doença atual continua a ter de ser declarada."],
  ART_S + ", com a Lei n.º 75/2021.", ["seguro", "créditohabitação", "direitos", "imobiliário", "infoimobiliária"])
m("20261213v2", "CPCV: a forma exigida", "CPCV: quando o contrato-promessa nem chega a valer",
  ["CPCV: quando nem chega a valer.", "Tem de ser escrito e assinado pelas duas partes.", "Com reconhecimento presencial das assinaturas.", "Quem as reconhece tem de certificar a licença de utilização ou de construção.", "Sem esta forma, o contrato é inválido."],
  ART_D + ".", ["CPCV", "comprarcasa", "licençadeutilização", "imobiliário", "infoimobiliária"])
m("20261213v3", "Transferir o crédito: esperar pelo OE2027?", "Transferir o crédito já, ou esperar pela lei do OE2027?",
  ["Transferir o crédito já, ou esperar pelo OE2027?", "O Orçamento foi aprovado a 24 de novembro.", "Prevê suspender a comissão de reembolso na taxa variável até 31 de dezembro de 2027.", "Ainda falta a promulgação e a publicação: só então se conhece a redação final.", "Na taxa fixa, nada muda. Com taxa variável e sem pressa, acompanha a publicação."],
  ART_T + ", com simula.pt e ECO (18/11/2026).", ["créditohabitação", "OE2027", "transferirdebanco", "imobiliário", "infoimobiliária"])
m("20261213c", "IRS das rendas: que taxa se aplica", None,
  ["IRS das rendas: que taxa se aplica?", "Habitação, renda até 2 300 € por mês: 10% nas rendas recebidas até 31/12/2029, salvo taxa mais favorável.", "Habitação permanente, contratos longos: 15%, 10% ou 5%.", "Não habitacional: 28%.", "Compensa englobar as rendas? Em regra, não.", "Guarda este carrossel."],
  ART_R + ", com Código do IRS e Portal das Finanças.", ["IRS", "arrendamento", "senhorios", "imobiliário", "infoimobiliária"])
m("20261213i", "Transferir o crédito: 10 dias úteis", None,
  ["10 dias úteis.", "É o prazo que o banco antigo tem para enviar ao novo os elementos necessários, depois de o pedido ser aprovado.", "Por exemplo, o capital em dívida e o tempo de contrato já decorrido."],
  ART_T + ".", ["créditohabitação", "transferirdebanco", "banco", "imobiliário", "infoimobiliária"])

# horas de Lisboa (v1, v2, v3, c, i); em dezembro Lisboa = UTC
T = {7: ("09:30", "13:45", "20:15", "11:15", "16:45"), 8: ("10:00", "14:15", "19:30", "15:00", "17:15"),
     9: ("09:15", "13:15", "20:45", "12:00", "16:15"), 10: ("10:30", "14:30", "19:45", "11:30", "16:30"),
     11: ("09:45", "13:30", "21:00", "15:30", "17:00"), 12: ("10:15", "14:00", "19:15", "12:15", "15:45"),
     13: ("09:00", "14:45", "20:00", "11:45", "16:00")}
def utc(day, hhmm, add=0):
    h, mi = map(int, hhmm.split(":"))
    x = dt.datetime(2026, 12, day, h, mi, tzinfo=ZoneInfo("Europe/Lisbon")) + dt.timedelta(minutes=add)
    return x.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:00.000Z")
assert set(M) == set(D) and len(D) == 35
assert not any("—" in v["legenda"] or "—" in (v["titulo"] or "") for v in M.values())
assert all(len(v["titulo"] or "") <= 100 for v in M.values())
assert all(v["legenda"].rsplit(chr(10), 1)[1].count("#") == 5 for v in M.values())
assert all("(Link também na bio.)" in v["legenda"] for v in M.values())
