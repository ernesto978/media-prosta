# Produção de peças para as redes do artrose.pt

Mesmo método do prostata.pt (pasta `producao/` na raiz), adaptado à marca laranja do artrose.pt.
Tudo o que é do artrose.pt fica dentro de `artrose/`: `producao/`, `m/` (media final), `fotos/` (fotos de fundo usadas) e `fila/fila.json`.

## Como se usa
1. Escrever um `spec.json` numa pasta de trabalho, com as fotos de fundo ao lado.
2. `python3 artrose/producao/render.py spec.json saida/`
3. Copiar os resultados para `artrose/m/`, fazer commit e push.
4. URL público para o Planable: `https://cdn.jsdelivr.net/gh/ernesto978/media-prosta@<SHA_DO_COMMIT>/artrose/m/<ficheiro>` (SHA completo do commit).

## Formato do spec.json
Igual ao do prostata.pt (ver `producao/LEIA-ME.md`), mas com estes temas:
- `exercicio` (laranja), `tratamento` (azul-ardósia), `alimentacao` (âmbar), `diaadia` (laranja-tostado: dor, sono, calçado, ajudas, trabalho, viver com artrose).
- Nomes de ficheiro: `img-<tema>-<assunto>.jpg`, `car-<tema>-<assunto>-NN.jpg`, `vid-<tema>-<assunto>.mp4` (a capa sai como `capa-...jpg`).
- Vídeos com 25 a 35 s (cenas de 4 a 6 s).
- Último slide/cena: «Faça o teste em artrose.pt» SÓ se a página https://artrose.pt/teste/ estiver publicada; senão «Saiba mais em artrose.pt».

## Fotos de fundo
- Geradas com o fal (`fal-ai/flux/schnell`, `image_size` 896x1120, 4 passos, jpeg), sempre «no text».
- Uma foto NOVA por peça; nunca reutilizar (ver `artrose/m/` e `artrose/fotos/`).
- Pelo menos 1 em cada 3 peças com pessoas do público-alvo (homens e mulheres com mais de 50 anos, ativos, aspeto natural e sóbrio; nunca tristes, doentes ou em sofrimento evidente). Variar o aspeto.
- Guardar as fotos usadas em `artrose/fotos/` (jpg, largura máx. 1080, qualidade 80).
- Pesos: imagens < 250 KB, slides < 150 KB, vídeos < 3 MB.

## Regras de conteúdo (do Marco)
- Português de Portugal; tratar o leitor por «você» sem usar a palavra (ex.: «Fale com o médico»).
- Só factos lidos nos artigos PUBLICADOS do artrose.pt (que citam NHS, NICE, OARSI, Versus Arthritis, SPR, etc.). Nunca inventar números, regras com nome nem histórias.
- Fontes sem destaque ao Reino Unido (regra do Marco, 15/12/2026): a linha da fonte é só o nome («Fonte: NHS e NICE.»), sem «(Reino Unido)», sem «britânico/britânica», sem frases «No Reino Unido, ...» e sem avisos do tipo «As práticas em Portugal podem diferir». Vale para legendas e para o texto das imagens (incluindo o campo «fonte» do spec). Não esconder a fonte, só não a evidenciar.
- Não afirmar que suplementos (glucosamina, condroitina, colagénio, curcuma) funcionam ou não, além do que o artigo publicado diz.
- Legendas: primeira linha = título; 3 a 5 linhas curtas com factos (uma frase por linha); linha da fonte; fecho «Saiba mais em artrose.pt (link na bio).» (ou «Faça o teste em artrose.pt (link na bio).» se o teste estiver publicado) e «Informação geral. Não substitui a consulta com um médico.»; hashtags `#artrose`, uma ou duas do tema, `#artrosept`.
- Escrever «e-mail» com hífen, se aparecer. Sem travessões longos (usar «-»).

## Música dos vídeos (regra do Marco, 14/12/2026)

A música são faixas reais na pasta `musica/` da raiz do repositório (23 faixas do Pixabay escolhidas pelo Marco). Nunca usar outras.
O render.py escolhe a faixa sozinho pela data de publicação: pôr SEMPRE no spec de cada vídeo o campo `"data": "AAAA-MM-DD"` (dia em que o vídeo sai). Assim, vídeos seguidos nunca repetem a faixa.
Não usar `"bpm"` nem `"musica"` (eram dos presets antigos, já não existem). Na fila, guardar no campo `musica` o nome do ficheiro que o render.py mostra («música: ...»).

## Ligações de media

Se o jsDelivr der 403 num ficheiro acabado de enviar, usar para os .jpg o URL raw.githubusercontent.com/ernesto978/media-prosta/<SHA>/artrose/m/<ficheiro>. Os .mp4 continuam no jsDelivr@SHA.
