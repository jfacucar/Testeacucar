# App de conferência de pulverização — DJI Agras T70P

Documento de passagem. Cole isto na primeira mensagem de um projeto novo para
continuar de onde paramos.

---

## 1. O que é

Aplicativo de página única para conferir parâmetros de pulverização agrícola com
drone **DJI Agras T70P**. Uso pessoal do dono, no campo, no celular, no Maranhão
perto de Barra do Corda (latitude **-5,95**, longitude **-45,55**, região do
MATOPIBA). Não é comercial e não será distribuído.

Quem usa no dia a dia: equipe de prestação de serviço.

## 2. Onde está

| | |
|---|---|
| Site no ar | https://jfacucar.github.io/Testeacucar/ |
| Repositório | `jfacucar/Testeacucar`, branch `main` |
| Artifact do Claude | https://claude.ai/artifact/U94WpPN68h64SeKEWZLK4m |
| Arquivo-fonte único | `index.html` — sem build, sem framework, sem servidor |

O app é **um arquivo só**. HTML, CSS e JS juntos. Qualquer alteração é nele.

## 3. Regras de trabalho combinadas

- **Fale em português do Brasil.**
- **Velocidade sempre em km/h**, nunca em m/s.
- **Não personalizar valores**: os limites são fixos, o usuário não edita.
- **Não mandar relatório do que está fazendo durante o trabalho** — só um resumo
  no final.
- **Mexer apenas na aba pedida.** Durante toda a sessão anterior a ordem foi
  "mexa apenas em Condições".
- Nunca pedir ao usuário para colar chave ou token no chat. As chaves ficam só
  no aparelho dele (localStorage).
- Testar no site publicado com Playwright antes de dar por pronto.

## 4. Estrutura do app

Abas por `location.hash`. Constante `ABAS`:

```
condicoes | calda | relatorio | planejar
```

### Limites do T70P (objeto `D` no código)

```js
vmax: 72        // km/h, velocidade máxima
vobst: 49.7     // km/h, máxima com desvio de obstáculo
w: [4, 11]      // faixa de aplicação, metros
tanque: 70      // litros
gota: [50, 500] // micrômetros
bomba: 30       // L/min com 2 bicos (40 L/min com 4)
```

Bicos: **LX07550SX** padrão, **LX09550SX** névoa opcional. 2 bicos de série,
4 opcionais.

As abas Calibração e Limites do T70P saíram a pedido do dono, e Pós-voo virou
Relatório de voo. A conferência de vazão contra a bomba não existe mais na tela.

### Fórmulas de calibração (todas em km/h)

```
vazão (L/min)      = taxa × faixa × v / 600
rendimento (ha/h)  = faixa × v × 1000 / 10000
velocidade máxima  = vazão_max × 600 / (taxa × faixa)
área por tanque    = tanque / taxa
```

Conferência que deve bater: taxa 15 L/ha, faixa 9 m, 25 km/h →
**5,63 L/min** e **22,5 ha/h**.

### Chaves de localStorage

```
voos.pulv.v1     histórico de voos (campo reg: registro completo em texto)
pulv.equip.v1    identificação do drone na ANAC e modelo do bico
pulv.gkey.v1     chave da API do Google (o usuário põe no aparelho)
pulv.ikey.v1     token do INMET (ainda não recebido)
```

## 5. Fontes de dados

| Fonte | Para quê | Situação |
|---|---|---|
| **Open-Meteo** `api.open-meteo.com` | clima atual, previsão horária, perfil de temperatura | funciona, sem chave |
| **Open-Meteo** `historical-forecast-api` | cruzar previsão passada com medição | usado na validação |
| **NASA GIBS** `gibs.earthdata.nasa.gov` | imagem de satélite GOES-19 Band 13 + fundo BlueMarble | funciona |
| **NOAA SWPC** `services.swpc.noaa.gov` | índice Kp (afeta RTK) | funciona |
| **Google Weather** | opcional, chave do próprio usuário | implementado |
| **INMET** `apiprevmet3.inmet.gov.br` | avisos oficiais | fora do ar na sessão toda |
| **Universidade de Wyoming** `weather.uwyo.edu` | radiossondagem, só para validar | usado offline |

### CEMADEN — descartado, não insista

CORS restrito: o cabeçalho existe mas vale
`Access-Control-Allow-Origin: https://ped.cemaden.gov.br`, só o site deles. Não
adianta pedir token. **Lição: sempre conferir o VALOR do cabeçalho CORS, não só
a presença.** Além disso não é token fixo, é login com e-mail e senha em
ped.cemaden.gov.br com JWT de 4 h.

### INMET: medição das estações sem token (24/12/2026)

O INMET respondeu ao pedido de token (e-mail de api@inmet.gov.br) sem mandar o token:
disse que os dados são públicos. A investigação, feita com a página de teste `diag-inmet.html` (já retirada do site; está no
histórico, commit 490c17a) rodando no
celular do dono (a rede desta máquina não alcança o INMET; os servidores aceitam a
conexão e ficam mudos), mostrou:
- `apitempo.inmet.gov.br/estacao/…` e `/estacao/dados/…` respondem **204 vazio** sem token;
  `/token/estacao/…/<chave falsa>` responde "CHAVE INVÁLIDA!". Ali só com token.
- `apitempo.inmet.gov.br/estacoes/T` (lista de estações) abre, mas não traz medição.
- **`apiprevmet3.inmet.gov.br/estacao/proxima/<código IBGE da cidade>` é aberto, tem CORS
  e entrega a estação operante mais próxima daquela cidade com a medição**:
  `{estacao:{NOME,CODIGO,LATITUDE,LONGITUDE,DISTANCIA_EM_KM,GEOCODE}, dados:{TEM_INS,
  UMD_INS, VEN_VEL (m/s), VEN_RAJ, VEN_DIR, DT_MEDICAO, HR_MEDICAO (UTC), CD_ESTACAO…}}`.
  Vários campos vêm `null` (a A221 de Barra do Corda veio sem vento às 14h).
- A lista de cidades do IBGE (`servicodados.ibge.gov.br/api/v1/localidades/estados/<UF>/
  municipios`) abre no navegador.

`reaisInmet` pega as 4 estações de `BASES` mais perto, acha o código IBGE de cada cidade
pelo nome (`munIbge`, `semAc`, lista guardada 30 dias em `pulv.mun.v1:<UF>`) e chama
`inmetAberto`. Só vale medição com vento, de menos de 3h30 e sem repetir estação
(`inmetBoas`); a distância mostrada é daqui até a estação que respondeu. Com token salvo
pelo administrador, `inmetToken` tem prioridade. Falha é silenciosa. Estações cujo nome
difere do nome da cidade no IBGE ficam de fora.

### Planilha do DJI SmartFarm

Não há API pública para Agras. O dono baixa o histórico em `.xlsx` e o app lê no
próprio aparelho (`lePlanilha`, `voosDJI`). A DJI não escreve as unidades;
conferidas em 19 voos reais do T70P: área em **m²**, volume em **litros**, uso
por **mu** (666,67 m²), velocidade em **m/s**, altura e faixa em metros. Linha
que não fecha entre área, volume e uso por mu fica de fora. "Body Code" é o
número de série, não o cadastro da ANAC.

Voo manual vem sem velocidade, altura e faixa: a área conta, a média usa só quem
tem valor. O município é o nome antes de "Região Geográfica" (`cidDJI`). Voos de
drones diferentes não se misturam, e o registro leva o nome do drone na DJI.

A planilha não tem coordenada nenhuma. O trajeto só sai em `.zip` de KML, pela
plataforma agms-us.dji.com, no computador. A maioria da equipe só tem celular.

Voo de outro dia não usa a leitura de agora: `climaVoo` busca o clima passado em
`historical-forecast-api.open-meteo.com` e o registro diz que é modelo.
No cartão 5 a pessoa escolhe Automático ou Manual (`clManual`, `clLido`). O digitado
vale para o registro e para o PDF, que dizem "digitado manualmente".
Nunca pôr planilha real no repositório: tem nome de piloto e de propriedade.

### Login e nuvem

Firebase por REST, sem biblioteca: Authentication (e-mail e senha) e Firestore.
`FB` no código guarda `apiKey` e `projectId`; não são segredo. Com `FB=null` o app
roda sem login. Quem protege é `firebase/regras.rules`, colado no console com o
e-mail do dono. Qualquer um consegue criar conta no Authentication, por isso só
vale quem tem ficha ativa em `usuarios/{uid}`, criada pelo administrador.

- `usuarios/{uid}`: nome, email, papel (`admin`, `empresa` ou `piloto`), ativo,
  `emp` (uid da empresa do piloto) e `bloq` (o administrador desativou; a empresa
  não pode religar). Quem usa Criar conta na entrada escolhe piloto ou empresa e
  grava a ficha com `ativo=false` e `pedido=true`, e só entra depois que o
  administrador libera na aba Administrador.
- `usuarios/{uid}/voos/{id}`: a aplicação em texto JSON. Apagar só marca `apagado`.
- `usuarios/{uid}/conf/rascunho`: o que está sendo digitado, vale o último.

- `usuarios/{uid}/voos/{id}_p`: print do mapa (JPEG em texto), baixado só ao abrir.
  No aparelho fica no IndexedDB `pulv`. O id também está em `pr` na aplicação.
- `config/chaves`: chave do Google e token do INMET, salvos pelo administrador na
  aba Administrador e usados por todas as contas (`cfgLe`, `cfgManda`).

Com login aparece a aba Conta, sempre a última da barra de baixo (`papel`): nome,
e-mail, situação da nuvem, trocar senha e sair. Não há mais botão de conta no topo.
Trocar minha senha e Sair da conta ficam juntos, no quadro do nome. A troca confere a atual, exige 8 caracteres e o
Firebase cancela o passe dos outros aparelhos, que saem em até 1 hora.

No aparelho os registros ficam no IndexedDB `pulv`, um por um (`vGrava`, `vLe`),
numa gaveta por conta. `env` marca o que falta subir. `sincroniza` roda a cada
45 s com a pessoa mexendo e a cada 5 min parada, por causa do limite de leituras
do Firebase grátis, e busca só o que veio depois do último documento visto.
Testado com o emulador do Firebase, incluindo tentativas de burlar as regras.

### Contas de empresa

A empresa é uma conta com papel `empresa`. Ao criar a conta ela escreve também o
**nome do responsável** (campo `resp` da ficha, aceito pelas regras), que aparece na
lista do administrador. Ela preenche os Dados da empresa uma vez
e adiciona pilotos em Conta → Meus pilotos (a mesma seção `#equipe`, com outro texto;
`papel()` troca os rótulos). O piloto da empresa não edita os dados da empresa: o app
copia os dela (`emprLe`, `EMPR`, chave `pulv.empr.v1:<uid>`) e usa no PDF. Quem liga o
piloto a uma empresa é a empresa, ao criar a conta, ou o administrador, pela lista.
Regras: a empresa lê e escreve só fichas com `emp` igual ao próprio uid, não muda
e-mail nem papel, não cria admin nem outra empresa e não mexe em quem o administrador
bloqueou; desativar a empresa desativa os pilotos dela. O piloto lê só o documento
`emp-<uid>` da empresa dele. Testado no emulador, inclusive tentando burlar.

### ID da empresa, convite e pedido do piloto

A ficha da empresa ganha `cod`: um ID de 8 caracteres do alfabeto sem letras que se
confundem (`idNovo`, `idNorm`, `idVale`, `idBonito`), mostrado como `7K3M-9QT2` em
Conta → Meus pilotos, com Copiar ID, Copiar link de convite e Gerar outro ID
(`eqIdMostra`). O piloto escreve esse ID em `ped`, na própria ficha, ao se cadastrar
(campo `#lg-id`) ou depois, em Conta → Minha empresa (`ctEmpMostra`, `ctEmpManda`).
`ped` não dá acesso a nada: a empresa acha quem pediu com uma consulta `ped == cod`
(`leEquipe`, `quemTem`), e só o Aceitar dela grava `emp` e `ativo` (botões
`data-aceita`/`data-nega`). Trocar o `cod` invalida o ID e o link antigos. A empresa também pode **tirar o
piloto dela** (botão `data-sai`, que apaga `emp` e limpa os voos dele do aparelho);
a conta do piloto continua, e ele pode pedir entrada em outra empresa.
**Desativar e reativar conta é só do administrador** (pedido do dono): a empresa não vê
o botão, e a regra recusa se ela tentar mudar `ativo` de um piloto dela.

O link é `…/#conv=CODIGO`: `convLe()` roda antes de tudo, guarda em `lgConv` e limpa o
endereço (senão `abre()` trataria como aba); `convUsa()` preenche o campo depois do
login. **Com o app já aberto o link só troca o endereço, sem recarregar**: por isso o
`hashchange` trata `#conv=` antes de chamar `abre()`. Quem abre o convite logado como
empresa ou administrador, ou piloto que já tem empresa, recebe um aviso na tela. Decisão do dono: quem entra por ID é liberado pela empresa, sem passar por ele;
ele segue podendo desativar, e a empresa não religa quem tem `bloq`.

### A empresa e os relatórios dos pilotos

As regras deixam a empresa **ler** os voos de quem tem `emp` igual ao uid dela, e
escrever neles só a marca de apagado (`dados` vazio ou `{"em":n}`), nunca conteúdo
novo. No app a carga é **sob demanda**: `#pil-b` com a janela `#pil-j` (7, 30, 90 dias
ou tudo) põe `pilPede` e chama `sincroniza(true)`, que naquela passada inclui os
pilotos em `gente` e usa `startAt` por `atualizado`; `#pil-st` diz quantos leu. Há
espera de 2 min entre cargas (`pilHora`). O relógio de 45 s / 5 min **nunca** busca
voos de piloto: no plano grátis isso custaria ~1.800 leituras por dia por empresa.
A empresa filtra por pessoa em `#quem`, vê a coluna "Registrado por", e pode apagar um
de cada vez, com a pergunta dizendo quem registrou; "Escolher relatórios" só marca os
dela. A faxina local de `sincroniza` passou a guardar também os voos dos pilotos dela.

### Cadastros: clientes e produtos

Ficam dentro da Conta, sem botão próprio na barra (pedido do dono, para não ter muita
aba). Sem login não há Conta, e os dois dividem o botão Cadastros. A de clientes serve para cadastrar proprietário, documento, telefone e propriedades. O cliente fica
na mesma coleção dos registros, com o campo `cli` (`cadGrava`, `cliMostra`), e assim
usa a mesma sincronização e as mesmas regras do Firestore. Cada pessoa vê os dela, e
o administrador vê todos. `cliUsa` preenche o relatório, que guarda a própria cópia:
editar ou apagar o cliente não muda relatório salvo. Produto é igual, no campo `pdt`
(`pdtMostra`): escolher um troca nome, dose, formulação, classe e adjuvante juntos.

Os produtos têm `tipo`, e Meus produtos tem uma página para cada (`PAGS`): herbicidas,
inseticidas, fungicidas, sementes e outros. Cadastro antigo, sem tipo, é achado pelo nome
no Agrofit. Dentro da Conta cada aba mostra só o que é dela; sem login as duas dividem o
botão Cadastros e aparecem as pílulas (`.cadp`). A lista vem com os mais usados primeiro.

Adjuvante e óleo mineral não pedem formulação, classe nem adjuvante. **Semente** tem os
campos da embalagem (`SEM`: marca, espécie, cultivar, categoria, lote, safra, germinação,
pureza, valor cultural, validade, tratamento), é medida em kg ou g e não procura no
Agrofit. Escolher uma semente no relatório põe a atividade em Semeadura: aí "Calda gasta"
vira "Semente aplicada (kg)", a taxa real sai em kg/ha e é comparada com a quantidade por
hectare da aba Calda. Cada produto do relatório tem **Total usado**, preenchido sozinho
com dose × área enquanto a pessoa não digitar o dela, e vai na coluna DOSAGEM do PDF.

### Equipamentos

Quadro na Conta: drone e misturador, um registro por pessoa (`eqp-<uid>`, campo `eqp`) na
mesma coleção, sem regra nova. `dr()` devolve o drone escolhido, ou o T70P. Só o **tanque**
e os **bicos** (`bi`, `nb`, `bicosPoe`) mudam de um drone para outro: vento (6 m/s, igual em todos nas páginas da DJI), temperatura
e os demais limites continuam os do T70P. A Calda divide a mesma calda pelo misturador.

### Unidade da dose

Líquido em L ou mL, pó em kg ou g (`UNS`). Toda conta usa `doseB()`, já em L ou kg; nunca
multiplicar `num("dose")` direto. `qtd()` escreve o resultado. De 20 L ou kg por hectare
para cima a tela pergunta se não era mL ou g.

### Procurar pela molécula

`agrofit.json` tem os produtos de pulverizar com registro ativo, por combinação de
moléculas (os sais de 2,4-D, picloram e glifosato contam como um só). Vem do Agrofit
(MAPA, CC BY) por `tools/agrofit.py`; rodar de novo para atualizar. A pessoa
escolhe (`molM`) entre molécula, que abre a lista de marcas, e nome comercial, que já
seleciona o produto no toque. O Agrofit não diz o que pode ir por drone: a tela manda
conferir a bula. A dose nunca é preenchida, porque a concentração muda entre marcas.

### Um voo não passa para o outro

`regId` liga o formulário ao registro que ele salvou: salvar de novo corrige, não
duplica. `limpaRel` zera tudo menos piloto, drone e bico, e roda em Novo
relatório, ao importar e quando a pessoa diz que é outro voo. A assinatura guarda
a marca dos dados assinados (`assBase`) e cai se algo mudar. A leitura do clima só
vale perto do horário do voo (`leituraVale`).

`sw.js` guarda uma cópia da página para abrir sem internet.

No cartão 2, **Onde e quando**, ficam juntos o mapa, o print, a direção dos tiros e
o Clima do voo (pedido do dono: tudo que é do lugar no mesmo cartão).

### Diário e lista da DJI

No diário, **Escolher relatórios** liga as caixas de marcar (`diaEsc`, `diaModo`),
com Marcar todos e Apagar os escolhidos; apagar segue a mesma regra de sempre
(`apag` com conta, fora da lista sem conta). Na lista lida da planilha da DJI dá
para **Tirar da lista** um talhão ou limpar a lista toda, antes de preencher.

### Relatório operacional em PDF

`folha` desenha a folha A4 num canvas, no modelo da empresa, e `fazPDF` embrulha
a imagem num PDF, sem biblioteca. `relDados` tira a foto dos campos e vai em `rel`
na aplicação, para refazer o PDF depois. Mapa vai no croqui; print vai na página 2.
Dados da empresa (registro, agrônomo, técnico, logo) são de cada conta: registro
`emp-<uid>`, campo `emp`, preenchidos na aba Conta (`empDe`). O PDF usa os de quem fez o
voo, mesmo aberto pelo administrador. O `emp` de `config/chaves` é o formato antigo: só o
administrador ainda o vê, até salvar os dele, e aí ele sai de lá. Nunca pôr nome, CPF ou CREA no código: o
repositório é público. Só há um turno.

### Mapa da área

Tela cheia aberta na aba Relatório (`abreMapa`). Leaflet 1.9.4 vem do jsDelivr com
verificação de integridade, só quando o mapa abre. A imagem é Esri World Imagery;
o crédito na tela é obrigatório e acima do zoom 17 a região não tem foto. A área
(`medeArea`) foi conferida com pyproj. A planilha da DJI não traz coordenadas: o
mapa abre no município, e o trajeto entra pelo KML (`leKML`), ainda não testado
com arquivo real da DJI. O que foi marcado e não usado fica em `mpRasc`.

Marcando **um ponto só**, o botão vira **Puxar coordenada** (`soPonto`): ele leva
aquele ponto para o campo Coordenadas e não mexe na área já marcada. Com 3 cantos ou
mais, continua sendo Usar no relatório.

## 6. Normas e cálculos agronômicos

- **Delta T** pela equação do psicrômetro (Magnus, 1000 hPa), trocada a pedido do
  dono: Stull errava até 0,8 °C e no calor dava verde onde era amarelo.
- **Cores do Delta T** (decisão do dono, tabela do Grupo Coxilha/UFSM): verde de
  2 a 8, amarelo abaixo de 2 e de 8 a 10, vermelho acima de 10, sem exceção para
  gota grossa. Temperatura e umidade não têm limite isolado: o cartão de
  temperatura usa a cor do cruzamento, salvo fora de 0 a 40 °C. Função `zonaDT`.
- **Rajada** acima de 20 km/h é vermelho, não voar (decisão do dono, que pediu
  21,4 km/h como não voar; o limite da DJI é 21,6).
- **Classes de gota**: ASABE S572.3 / ISO 25358. A DJI **não** publica classes —
  só "Droplet Size 50–500 μm". A divisão fina/média/grossa vem da norma
  internacional, não do fabricante. Isso foi verificado no site oficial e no
  manual em PDF.
- Função no código:
  ```js
  function classe(g){return !isFinite(g)?"—":g<150?"Muito fina":g<197?"Fina"
    :g<272?"Média":g<353?"Grossa":g<487?"Muito grossa":"Extrem. grossa"}
  ```
- **Portaria MAPA nº 298/2021** como base regulatória. O art. 10 define os
  campos do registro; `faltaReg` confere quais faltam. O diário não tem limite
  de voos, porque a guarda é de 2 anos.

### Aba Calda (refeita)
Cinco partes: 1) hectares e vazão em L/ha (campo `taxa`; o dono não quer L/min, velocidade nem faixa nesta aba); 2) até 5 produtos
(1 = `prod/un/dose`, 2–5 = `c{k}n/d/u/f/r`, espelhados em `p{k}n/d/f` do Relatório; `prodN` controla quantos aparecem); 3) quanto de
cada produto na área, por tanque e por misturador, e a água (= volume − líquidos; sólidos não contam); 4) ordem de mistura; 5) cuidados.
- Ordem (Embrapa Soja, Documentos 437, 2021, p.16–17): água até 2/3, agitação, condicionadores/antiespumante, WP, WG/SG, SC, SL, EC,
  adjuvantes, foliares, completar. Siglas que a fonte não posiciona (SE, ME, EW, OD, CS, DF, SP, GR…) ficam depois dos EC e o app diz que
  a posição não está confirmada; sem formulação, pede para informar. Outras fontes divergem: a bula manda.
- Cuidados só com fonte, nunca "é compatível": teste de jarra, 2 h (Doc. 437); calda concentrada de drone (Doc. 474, 2025); 3+ produtos;
  herbicida + foliar (Oliveira et al. 2021, acadêmica); SC antes de SL; auxínico antes de glifosato. IN MAPA 40/2018: rótulo manda.
  Avisos azuis ficam atrás de um botão "i" (a pessoa toca para ler). Sem parâmetros do drone escritos na aba. Produto 1 não tem pílulas Líquido/Em pó: a unidade é a lista `#un` (L/ha, mL/ha, kg/ha, g/ha). Adjuvante e óleo mineral têm cartões próprios (adjuvante em cima, antes do produto 1; óleo embaixo, depois dos produtos; a ordem de MISTURA continua a da Embrapa). O óleo sugere os óleos minerais registrados no Agrofit (lista `Óleo mineral`); adjuvante puro é venda livre, sem registro no MAPA (ato SDA 2017), então não existe lista oficial e o campo sugere os adjuvantes de "Meus produtos". Cartões na Calda (ids `ad*`/`ol*`, unidades L/ha, mL/ha e % v/v = taxa × % ÷ 100), fora dos 5 produtos e ainda sem espelho no Relatório. Design feito por equipe de 2 designers (entrada e resultado): cartões, campos de 52 px, produtos 2–5 recolhíveis, resultado com números grandes.
- Excluir: botão em cada produto 2–5 (os de baixo sobem e o Relatório acompanha), "Limpar produto 1", "Limpar" no adjuvante e no óleo. O seletor "Procurar produto" tem chips de categoria (Todos, Herbicidas, Fungicidas, Inseticidas, Acaricidas, Outros); em "Todos" separa por categoria (10 de cada). Teste: `ex.js`.
- Testes: `cd.js` (conta e ordem), `cd320.js` (telas estreitas); `dz`/`cadn` seguem valendo (ids `o-ptot`, `o-ptk`, `o-mp`).

## 7. Inversão térmica — leia antes de mexer

O ponto mais delicado do app, e o mais testado.

**O problema:** a previsão só publica temperatura a **2 m** e a **80 m**. O drone
voa entre **4 e 20 m**. O cartão mede uma camada que não é a do voo.

**Como está implementado:** um único modelo (`models=gfs_seamless`) na chamada,
nunca misturar modelos. Diferença `T80 - T2` mais altura da camada limite.
Limiares escolhidos sem norma que os sustente.

**Validação feita:** 447 radiossondagens baixadas (Belém 82193, Porto Velho
82824, Manaus 82332, Macapá 82099, Vilhena 82965, Boa Vista 82026), 180
cruzadas com a previsão do mesmo ponto e hora.

Resultado com a amostra completa:

- 38 de 180 noites (21%) tinham inversão real na faixa de 4 a 20 m
- O cartão **pega 24 de 38 (63%)**, com **10% de alarme falso**
- Quando diz "nada acima de 80 m", **erra em 7 de cada 100 noites**
- Topo mediano da inversão: **152 m** (não 64 m — número antigo, de amostra
  pequena demais, já corrigido no app)
- Por hora local: **21h → 34 de 58 com inversão; 9h → 4 de 122**

Isso confirma o conhecimento de campo do dono: **entre 7h e 17h a inversão é
praticamente nula.**

A nota "Sobre o cartão de inversão térmica" saiu da tela a pedido do dono. Não
recolocar. Os números da validação ficam só aqui.

**Postura obrigatória do cartão:** serve de **alarme, não de garantia**. Nunca
dá sinal verde, nunca conta como condição boa. O teste que alcança a altura real
de voo é o da fumaça — se espalha para os lados em vez de subir, o ar está preso.

## 8. Satélite — o que foi aprendido

- Quadros GOES-19 Band 13 infravermelho, sobre fundo de terreno BlueMarble,
  combinados com `mix-blend-mode: screen`.
- **A hora que o satélite ainda não varreu volta como JPEG preto de 420 px, sem
  erro nenhum.** Carrega normalmente e passaria por quadro bom. A detecção
  desenha num canvas de 12 px e descarta se for preto inteiro
  (`crossOrigin="anonymous"` é obrigatório para ler o canvas).
- O atraso do GOES varia de 20 a 40 minutos. O app pede **9 quadros desde 10
  minutos atrás** e mostra os que existirem, em vez de fixar um atraso.
- Zoom de 5 níveis: `SATZ = [0.65, 1.25, 2.5, 5, 9]` — meio-lado do quadro em
  graus. 1 grau de latitude ≈ 111 km.
- Faixa de previsão à frente: 6 horas, mostrando **chance de chuva** em destaque.

### Rumo da nuvem — tentado e descartado

Programei a medição do deslocamento entre quadros. Deu resultado, e **estava
errado**. Correlação apontou nordeste, centro de massa apontou noroeste, e o
vento em altitude concordava com o segundo. Motivo: a área de nuvem **cresceu
49% em uma hora**, dos dois lados. Nessa região a nuvem nasce e morre no lugar
mais do que caminha, então a conta mede o crescimento achando que é
deslocamento. **Não refazer sem resolver isso.**

### Planejar (era Véspera)

A aba pergunta o dia e a hora e mostra o veredito de cada um dos quatro centros
(`VPM`: ECMWF pelo met.no, ICON, GFS e GEM pelo Open-Meteo, hora a hora, até 9 dias).
`vpJulga` usa os mesmos limites da aba Condições, e os avisos do INMET valem para a hora
escolhida (`avisos(la,lo,quando)`). Maioria dizendo que dá: pode planejar; empate: plano
B; aviso oficial no ponto: adiar. A resposta fica guardada 30 min, então trocar só a hora
não pergunta de novo. Os quatro sites viraram um detalhe no fim.

## 9. Layout da aba Condições (aprovado, não mexer sem pedir)

As quatro maquetes das propostas de layout (`proto.html`, `proto2a.html`, `proto2b.html`,
`proto3.html`, de 23/12/2026) foram retiradas do site: ficavam soltas na raiz, sem uso. A
escolhida (`proto3.html`, com o céu ilustrado) é a que está no app. Estão no histórico, nos
commits c1bd781, 8258ea8 e 5d6957b.

Ordem na tela:

1. Cena da lavoura (`cena`), com temperatura, vento e a hora de agora. O céu
   segue `CL.momento`; o drone aplica no "bom", paira na ressalva e fica
   pousado no "não"
2. Veredito, com os dois piores motivos, a hora da leitura e o botão de ler.
   Ao rolar a tela, ele continua numa faixa no topo (`#vfix`)
3. Mostradores: vento e rajada (bússola), Delta T (arco), depois chuva,
   inversão, sinal RTK, sol, gota e nuvens. Cor sempre com palavra e ícone
4. Bloco **"Do seu trabalho"**: régua de gota e pílulas
5. **"Por que esse veredito"**, do pior para o melhor
6. Satélite com barra de tempo e as próximas 6 horas em onda (`ondas`): chuva
   na frente, nuvem atrás, as duas na mesma escala de 0 a 100%

A leitura vale 30 minutos (`VENCE`): depois a tela pede "Leia de novo". Isso é
só desta tela; o clima do registro continua com a regra de `leituraVale`.
Se a releitura falhar a menos de 5 km da anterior, a anterior segue valendo até
vencer; em outro lugar, é apagada.

A leitura fica guardada no aparelho (`CLK`, `clGuarda`, `clVolta`): fechar e abrir o
app traz a última, se tiver menos de 6 horas. Cuidado: o que é NaN volta do JSON como
`null`, e `isFinite(null)` é verdadeiro — por isso `clVolta` devolve os nulos para NaN.
Só dá para ler de novo a cada 5 minutos (`ESPERA`, `podeLer`, `btLer`): o botão fica
desligado até lá. **O administrador não tem essa espera** (pedido do dono): `podeLer` libera quando `USU.papel==='admin'`. Testes que leem duas vezes precisam recarregar a página.
**Ver o clima de uma cidade saiu a pedido do dono** (não havia como ela voltar).

O visual das outras abas fica no segundo `<style>`, que deixa a **Calda de fora
de propósito**: o dono pediu para não mexer nela. A barra de baixo é comum a
todas. No Relatório, item novo em `faltaReg` precisa entrar também em `FCAMPO`.

### Bloco da gota

- **Régua** de 50 a 500 µm, com faixas proporcionais às classes
  (`flex: 99/47/75/81/134/14`), marca deslizante, campo numérico e nome da
  classe — os três mostram a mesma gota e andam juntos.
- **Pílulas** no lugar de listas, guardando o valor em `input type=hidden`
  (`#tipo`, `#alvo`), então o resto do app lê igual a antes.
- Tipo de produto: herbicida, fungicida ou inseticida, dessecação (`her`, `fi`,
  `des`). Muda o limite de vento e a gota de referência. A referência é a **média
  das bulas** lidas no estudo do dono e na ADAPAR, convertendo a classe de gota
  (ASABE S572.1) no meio da faixa: herbicida 345 µm em 22 bulas, dessecação 315 em 7,
  fungicida e inseticida 276 em 10 (`ALVO`). É média: a bula do produto manda mais.
- Sensível a favor do vento: nada por perto / lavoura, apiário ou casa.
- **A opção "Não informar" foi removida de propósito.**

Atenção ao mexer: testes antigos usavam `selectOption('#tipo')`, que quebra
agora. O certo é `click('#p-tipo .pill[data-v="..."]')`.

## 10. Testes Playwright

Ficavam em `/tmp/claude-0/s/021116273800/scratchpad/` — **essa pasta some
quando o container é reciclado**. Se forem necessários de novo, refazer.

Cobertura que existia: condições (6 casos), regressão das 6 abas em 390 px sem
rolagem lateral, avisos do INMET, Kp, lixo no localStorage, inversão (incluindo
um caso que falha de propósito se o cartão voltar a tranquilizar), zoom, quadros
do satélite, classes de gota, régua e pílulas (12 casos), ordem dos blocos, e o
site publicado.

Padrão usado: viewport 430×932, `locale pt-BR`, `timezoneId America/Fortaleza`,
geolocalização -5,95 / -45,55, e contagem de erros de console (tem de dar zero).

## 11. Pendências

**Decisões que são do dono** (perguntei e não respondeu):


**Trabalho em aberto:**

- Token do INMET pedido por e-mail a cadastro.act@inmet.gov.br, sem resposta.
- Confirmar `apiprevmet3.inmet.gov.br/estacao/proxima/{codIBGE}` quando o INMET
  voltar — daria estação a 69 km com vento, sem token.
- Métricas sugeridas e não feitas: vento a 80 m por perfil logarítmico, chuva
  adiante entrando no veredito, VPD, índice UV.
- Outros drones Agras (T50, T25, T100) — adiado desde o começo, por pedido.
- Ideia não discutida: gráfico de vento e Delta T ao longo do dia, para ver a
  janela boa de aplicação de relance.

**Extras da conta de empresa que o dono pediu para deixar planejados** (ainda não
feitos; conferir as fontes antes de fixar prazo no app):
1. Fechamento mensal do MAPA: rascunho do relatório consolidado até o dia 15 do mês
   seguinte (Portaria 298, art. 11), apontando o que falta em cada voo. O formato de
   envio no SIPEAGRO não foi confirmado.
2. Pacote de fiscalização: registros, mapas e receituários por período ou cliente
   (guarda mínima de 2 anos, art. 19).
3. Documentos com vencimento: registro no MAPA, AGED/MA, ART do agrônomo e cadastro
   do drone, com aviso antes de vencer.
4. Orçamento e fechamento por hectare com a tabela da própria empresa; o app não
   sugere preço.

## 12. Hosts liberados na rede da sessão

Se abrir sessão nova na nuvem, estes precisam ser liberados de novo:

```
api.open-meteo.com          geocoding-api.open-meteo.com
gibs.earthdata.nasa.gov     services.swpc.noaa.gov
apiprevmet3.inmet.gov.br    apitempo.inmet.gov.br
weather.uwyo.edu            ag.dji.com
dl.djicdn.com               www.ncei.noaa.gov
```

## 13. Avisos para quem continuar

- **Indicador que erra é pior que indicador ausente.** Duas vezes nesta sessão a
  coisa certa foi apagar algo que já funcionava: a estimativa de rumo da nuvem e
  os números antigos da inversão. Prefira não dizer a dizer errado.
- **Amostra pequena engana.** Com 34 sondagens a conclusão foi "o cartão não
  pega nada"; com 180 foi "pega 3 de cada 5". Não concluir de 5 casos.
- Commits nesse repositório podem pedir que a mesma chamada seja repetida uma
  vez. É esperado, não é erro.
- Ao falar do artifact, diga "criei" ou "atualizei", nunca "publiquei".
