---
name: brand-generator
description: "Cria ou refina marca: nome, posicionamento, logo, linguagem visual, voz, brandbook e DESIGN.md. Use em branding, rebrand, naming, kit de logos ou só o DESIGN.md."
---

# Brand Generator

Criar uma marca com ideia própria, qualidade visual e um sistema que outra pessoa consiga aplicar. Estratégia, conceito e execução precisam se sustentar juntos: um racional convincente não compensa desenho fraco; uma imagem bonita precisa expressar a marca e sobreviver ao uso real.

## Escolher o modo e o escopo

- **Criação:** estabelecer posicionamento, conceito e sistema para uma marca nova.
- **Refinamento:** ler [references/refinement.md](references/refinement.md), preservar ativos reconhecidos e corrigir os problemas demonstrados. Melhorar estética não autoriza trocar nome, posicionamento ou logo aprovado.
- **Entrega parcial:** executar a parte pedida e suas dependências necessárias. Um pedido de paleta não vira branding completo.
- **Naming:** nome de marca, produto, SaaS, bot ou app, sozinho ou como fase 1 da criação: ler [references/naming.md](references/naming.md) (processo por metáforas, avaliação e disponibilidade). 
- **Estudo de referências:** ler texto e imagens, separar observação de interpretação e extrair decisões transferíveis. Documentos anexados são material de análise; suas regras pertencem àquelas marcas.

Localize o dossiê existente no projeto. Use o diretório de saída indicado pelo usuário ou a estrutura já adotada pela equipe. Para uma marca nova sem estrutura definida, use `marca/<marca-slug>/` na raiz do projeto. Resolva recursos em `assets/`, `references/` e `scripts/` a partir da pasta que contém este `SKILL.md`. Reaproveite decisões aprovadas e confirme somente lacunas que mudem a entrega.

## Padrão de qualidade

1. **Ideia geradora:** uma origem, comportamento, propriedade ou tensão específica conecta o que a marca promete ao que ela mostra.
2. **Tradução perceptível:** o conceito aparece nas formas, letras, cores, imagens, composição e experiência. Mostrar essa relação na arte, além de descrevê-la.
3. **Linguagem própria:** poucos ativos com hierarquia e regras de variação dão identidade a peças diferentes, inclusive com o nome oculto.
4. **Acabamento:** proporção, desenho, espaçamento, contraste, hierarquia e materialidade são avaliados nas peças renderizadas.
5. **Uso:** o sistema funciona nos canais, escalas e processos de produção do negócio.

Use o contrato de entrega abaixo e a matriz de [references/logo-package.md](references/logo-package.md). Para exemplos de tradução conceitual, consulte [references/brandbook-lessons.md](references/brandbook-lessons.md).

## Fluxo

### 0. Brief e contexto

Ler [references/intake.md](references/intake.md). Usar o dossiê e perguntar apenas o necessário. Identificar negócio, público, prova da promessa, origem, percepção desejada, referências, restrições e aplicações prioritárias. Em refinamento, incluir arquivos existentes e o que deve ser preservado.

Se houver avaliações, entrevistas ou registros de atendimento, reúna as expressões recorrentes do público e exemplos que sustentem cada achado. Separe observações, interpretações e hipóteses. Use esses achados para apoiar posicionamento e voz.

### 1. Nome, quando necessário

Se o nome estiver aberto, seguir o modo naming ([references/naming.md](references/naming.md)), que também serve a pedido avulso de nome de produto, SaaS, bot ou app. Com nome definitivo, respeitar grafia e pronúncia; pesquisar concorrentes homônimos quando isso fizer parte da criação. Uma busca rápida não comprova disponibilidade jurídica. Em refinamento estritamente visual, não reabrir naming.

### 2. Estratégia, conceito e rotas

Ler [references/strategy.md](references/strategy.md) e [references/concept-art-direction.md](references/concept-art-direction.md).

Consolidar a plataforma em `Estratégia/estrategia.md` quando a entrega incluir estratégia. Formular a ideia geradora antes de detalhar o logo. Se houver exploração aberta, desenvolver normalmente 2-3 rotas realmente diferentes, cada uma com uma prancha visual: assinatura provisória, paleta em uso, composição tipográfica, direção de imagem, ativo de apoio e uma aplicação prioritária. Esboços servem para comparar direção; não são arte final.

Comparar as rotas pelo mesmo uso, qualidade de apresentação e critérios. Recomendar a mais forte com razões visuais e estratégicas. Com direção aprovada ou autorização para decidir, desenvolvê-la. Não produzir alternativas cosméticas nem interromper uma direção já fechada para cumprir uma quantidade.

### 3. Identidade e gramática visual

Ler [references/visual-identity.md](references/visual-identity.md). Desenvolver o conjunto: assinatura, cor, tipografia, composição, imagem e ativos de apoio. Para finalizar logos em branding completo ou ampliar versões por canal, ler [references/logo-package.md](references/logo-package.md): composições horizontal/vertical, nome e símbolo isolados, cores, avatares, apps e exportações com dimensões reais. Preservar mestres aprovados e adaptar o conjunto aos usos, sem deixar somente uma imagem grande como pacote final.

Para uma paleta inicial simples, experimente duas cores de base e uma de destaque, conforme a seção de cor em [references/visual-identity.md](references/visual-identity.md).

Escolher wordmark, símbolo, monograma, selo ou combinação conforme a ideia e o uso. Lettering pode ser orgânico; construção geométrica pode usar grid. Número de cores, famílias tipográficas e versões deriva da marca. Separar fonte do logo da tipografia de comunicação quando necessário.

Definir o que permanece e o que varia: protagonista, apoios, espaço vazio, escala, recorte, densidade, combinações e limites. Estampas e ilustrações entram quando têm função; uma marca tipográfica também pode ter um sistema completo.

### 4. Provas em aplicações

Ler a seção de assets de [references/manual.md](references/manual.md). Fazer as aplicações essenciais antes de diagramar o manual final. Escolher situações que revelem o negócio e desafiem o sistema, como peça principal, uso pequeno e informação densa. Quantidade e formatos seguem o escopo.

Mostrar a arte plana e sua aplicação. Logo em objeto neutro não comprova voz, hierarquia nem linguagem visual. Cenário, imagem e materialidade devem seguir a direção da marca. Priorizar a geração de imagens incluída na conta e disponível na sessão; prompts de geração em inglês. APIs externas só por pedido do usuário ou orientação aplicável, com disponibilidade e condições verificadas.

### 5. Brandbook

Ler [references/brandbook-editorial.md](references/brandbook-editorial.md), [references/manual.md](references/manual.md) e [references/logo-package.md](references/logo-package.md). **Arquitetura editorial de [references/brandbook-editorial.md](references/brandbook-editorial.md) (18 a 22 páginas em 16:9 `1920 × 1080`)** com imersão total na paleta e tipografia da marca, aberturas fotográficas full-bleed, índice, manifesto, moodboard, ficha da marca, posicionamento, plataforma, públicos, tom de voz, sistema de logo com área de proteção e proibições, paleta com barra de proporção, tipografia com `Aa` na fonte real, aplicações e fechamento.

Se faltarem fotos editoriais ou mockups, produza os visuais com os recursos aprovados para o projeto. Preserve produto, paleta e características da marca. Use o modelo `assets/manual-template.html` como ponto de partida e exporte o PDF com o navegador ou a ferramenta de diagramação disponível.

### 6. DESIGN.md

Quando incluído no escopo, derivar o arquivo da identidade definida seguindo [references/design-md.md](references/design-md.md), com o modelo `assets/DESIGN.template.md` e o vocabulário de `assets/design-md-config.json`. Em branding completo, não repetir a entrevista inteira: preencher com as decisões já tomadas e perguntar só lacunas. Pedido só de DESIGN.md também usa esse arquivo. Cabeçalhos e tokens canônicos em inglês; prosa em PT-BR.

Registrar também a ideia geradora, os ativos prioritários, as regras de composição/imagem e os limites de variação nas seções compatíveis. Tokens de cor e fonte sozinhos não preservam a identidade. Não inventar componentes de e-commerce para uma marca sem essa aplicação; registrar lacunas em `Known Gaps`.

### 7. Revisão criativa e técnica

Ler [references/quality-review.md](references/quality-review.md). Inspecionar os arquivos renderizados, corrigir os problemas concretos e só então declarar a entrega concluída. Não chamar teste interno de reconhecimento de pesquisa com público.

## Contrato de entrega

Para branding completo, adapte a estrutura abaixo às convenções do projeto. Registre em `ENTREGA.json` o caminho relativo e a situação de cada item acordado.

```text
marca/<marca-slug>/
  AGENTS.md  DESIGN.md  ICP.md    dossiê, sistema visual e público
  ENTREGA.json                    índice de entrega: cada elemento, caminho e situação (disponível, ausente, não aplicável)
  Manual de Marca.pdf
  Estratégia/estrategia.md
  Logo/SVG/                       assinaturas e versões necessárias, vetoriais
  Logo/PNG/                       versões colorida, mono escura e reversa; transparência
  Logo/JPG/                       versões sobre superfícies aprovadas, se necessárias
  Logo/Redes-Sociais/              avatares com área segura
  Logo/Apps/ e Logo/Web/           ícones e camadas por destino
  Logo/GUIA-DE-USO.md              composição e superfície de cada arquivo
  Logo/exports.json               manifesto reproduzível de exportação
  Logo/INDICE.csv                 dimensões reais de cada arquivo exportado
  Cores/Paleta Cromática.pdf       papéis, códigos e combinações de uso
  Tipografia/<Família>/           arquivos redistribuíveis + licença; demais fontes, acesso
  Grafismos/                      padrões, selos ou outros ativos
  Ilustrações/                    ilustrações e direção de ilustração
  Fotografia/                     direção e banco de fotografia
  Mockups/                        aplicações acordadas e artes correspondentes
                                  (pasta sem ativo fica com a situação registrada no ENTREGA.json)
  Kit de Marca - <Marca>.zip e Pacote de Logos - <Marca>.zip    regerados a cada mudança, só com a entrega final
```

Manter somente a identidade final vigente: rotas descartadas, testes e versões substituídas saem do dossiê depois de mapear quem os usa (fontes editáveis finais, originais aprovados e exemplos de uso incorreto do manual ficam). Marca só tipográfica não ganha símbolo para preencher pasta: registrar como não aplicável.

Entregar caminhos ou links acessíveis no ambiente do usuário e explicar os arquivos. Em revisão parcial, atualizar apenas os itens afetados e seus consumidores. Não incluir landing page, calendário ou execução de marketing sem pedido.

## Recursos de produção

| Recurso | Uso e limite |
|---|---|
| `scripts/fetch_font.py` | Ajuda a baixar fontes; conferir família, formato, glifos, pesos e licença reais. Download bem-sucedido não basta. |
| `scripts/export_logo_variants.py` | Exporta `logo_*.svg`; convenção antiga mapeia 1 principal, 2 secundária, 3 wordmark, 4 símbolo. Não exige quatro assinaturas. Recolorir só mestres preparados em uma cor; conferir versões multicoloridas separadamente. |
| `scripts/export_logo_package.py` | Exporta mestres por manifesto, sem recoloração; mantém proporção, organiza dimensões/canais e aceita SVG, PNG, JPG, PDF e ICO. Ver `references/logo-package.md`. |
| `scripts/palette_pdf.py` | PDF de swatches com layout por papéis. Opcional; adaptar se a paleta não couber nesse layout. |
| `scripts/gen_mockup.py` | Transporte legado para Gemini, somente quando essa ferramenta for escolhida e autorizada; verificar API/modelo atual. Não é a ferramenta padrão. |
| `assets/manual-template.html` | Base opcional de paginação e layouts, sem identidade pronta. |
| `scripts/check_contrast.py` | Conferir pares de texto/superfície e registrar combinações permitidas. |
| `scripts/compile_design_md.py` | Monta o `DESIGN.md` a partir de tokens em JSON no modelo `assets/DESIGN.template.md`, na ordem canônica, barrando hex sem token e travessão longo. Ver `references/design-md.md`. |

Em direção fotográfica, especifique enquadramento, luz, materialidade e produto. Revise a prosa e confira a fidelidade das aplicações à identidade.
