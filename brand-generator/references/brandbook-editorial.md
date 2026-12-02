# Padrão editorial de brandbook

Aplique a arquitetura e o ritmo editorial à paleta, tipografia, voz e fotografia da marca. Use apenas materiais autorizados para a entrega.

## Princípios inegociáveis

1. **Imersão na própria marca:** o brandbook nunca parece um template branco/preto genérico. Capa, divisores, fundos claros, superfícies, tipografia e acentos nascem 100% da paleta e das fontes da marca.
2. **Impacto visual antes do texto:** logo após a capa, abrir com **1 a 2 lâminas de fotografia editorial full-bleed** com barra inferior na cor primária escura e legenda curta. Quem abre o manual sente o território da marca em 3 segundos.
3. **Sem poluição de UI:** sem badges genéricos de SaaS, sem cards apertados, sem pílulas decorativas artificiais. Usar respiro editorial, superfícies quentes/neutras da marca, tabelas hairline limpas e tipografia de alto contraste.
4. **Fotografia de nível editorial:** usar fotos reais aprovadas da marca quando existirem em alta qualidade. Quando a marca não tiver fotografia editorial ou aplicações suficientes, gerar cenas sob medida com a ferramenta disponível no projeto, em resolução adequada à página seguindo rigorosamente a paleta e o produto real da marca.

## Arquitetura padrão (18 a 22 páginas · 16:9 `1920 × 1080`)

| # | Página | Tratamento visual |
|---|---|---|
| 01 | **Capa** | Fundo pleno na cor escura principal, logo centralizado em destaque, subtítulo espaçado (`BRANDBOOK · ED. AAAA`) e tagline em itálico na cor de acento. |
| 02 | **Abertura Visual I** | Fotografia editorial full-bleed (82% superior) + barra inferior na cor escura com título editorial e tag na cor de acento. |
| 03 | **Abertura Visual II** | Segunda cena editorial (produto em uso, detalhe de materialidade ou díptico 2-up) + barra de legenda limpa. |
| 04 | **Índice** | Fundo claro oficial da marca, título editorial + lista numerada em 2 colunas (`00` a `10`) + símbolo/monograma ampliado à direita. |
| 05 | **00 · Manifesto** | Fundo pleno escuro principal, eyebrow em acento e 3 parágrafos curtos de alta força editorial. |
| 06 | **01 · Moodboard & Atmosfera** | Coluna esquerda com título e diretriz de luz/textura + 3 colunas de fotos verticais reais da marca à direita. |
| 07 | **Divisor `02 · Quem Somos`** | Fundo escuro pleno (ou cor secundária forte), número gigante em acento + título + subtítulo de 1 linha. |
| 08 | **02 · Ficha da Marca** | Tabela editorial hairline de 2 colunas: `Origem`, `Categoria`, `Entrega`, `Faixa percebida`, `Ambição`, `Regra criativa`. |
| 09 | **03 · Posicionamento** | 3 colunas limpas (`Território`, `Diferença`, `Prova`) em cartões claros sobre o fundo da marca. |
| 10 | **04 · Plataforma de Marca** | Fundo escuro pleno com tabela limpa: `Propósito`, `Promessa`, `Essência`, `Personalidade`, `Inimigo`. |
| 11 | **05 · Para Quem Somos** | 3 colunas de público (ICP) com blocos claros de `Precisa` e `A marca entrega`. |
| 12 | **06 · Tom de Voz** | Tabela comparativa com dois cabeçalhos coloridos (`Deve ser` em cor escura x `Não deve ser` em cor de acento) + exemplos `Soa como` / `Não soa como`. |
| 13 | **Divisor `07 · Como Aparecemos`** | Divisor pleno apresentando o sistema visual (logo, cor, tipografia e aplicações). |
| 14 | **07 · Conceito & Assinatura** | Logo em destaque à esquerda + racional de construção + 2 cartões à direita detalhando assinatura principal e descritor/símbolo. |
| 15 | **07 · Versões Oficiais do Logo** | Grade 2×3 limpa apresentando os mestres oficiais em fundos claro, escuro e neutro, com legenda abaixo de cada quadro. |
| 16 | **07 · Área de Proteção e Uso Correto** | 2 colunas: à esquerda diagrama visual de área de proteção + reduções mínimas (`mm` e `px`); à direita lista direta **Nunca** + demonstrações visuais de uso incorreto. |
| 17 | **08 · Paleta Cromática** | Blocos amplos de cor com nome, papel, `HEX`, `RGB` e `CMYK`. |
| 18 | **08 · Proporção de Cor e Contraste** | Barra horizontal proporcional de uso da paleta (`%`) + 2 quadros `Pode` e `Cuidado`. |
| 19 | **09 · Tipografia** | 2 cartões amplos lado a lado (um escuro ou claro para Display, outro para Corpo) com `Aa` gigante, nome da família, papel, pesos e alfabeto completo na fonte real. |
| 20 | **10 · Aplicações & Produto em Uso** | Prancha editorial de aplicações reais (site, embalagem, papelaria, social ou ambiente) com legendas objetivas. |
| 21 | **11 · Mensagens-Chave & Anti-Padrões** | Mensagens institucionais em destaque na cor de acento ou checklist de aprovação em 6 perguntas antes de publicar qualquer peça. |
| 22 | **Encerramento** | Fundo pleno escuro principal, logo centralizado e tagline em acento. |

## Fotos, fontes e arquivo

- **Mínimo de 6 fotos limpas por marca.** Limpa = sem texto por cima, sem anúncio, print de rede social, folha de contato, banner ou mockup. Anúncio e print vão para Aplicações, nunca para abertura ou moodboard. Faltando foto, gerar cenas de atmosfera, matéria, pessoas e lugares com a ferramenta disponível (sem produto da marca inventado, sem logo de terceiros, sem personagem licenciado) e conferir cada uma antes de usar.
- **Nenhuma página só de texto:** manifesto, posicionamento, plataforma, públicos, proporção de cor e checklist levam foto. As fotos giram pela lista sem repetir enquanto houver foto nova.
- **Fonte = a família escrita no DESIGN.md/spec**, não a primeira encontrada na pasta. Sem arquivo no kit, baixar o oficial livre (OFL, repositório `google/fonts`). Conferir no PDF (`pdffonts`) que display e corpo são as famílias certas.
- **PDF comprimido:** o Chrome embute cada foto sem compressão e repete a cada uso; passar o PDF pelo Ghostscript (JPEG 150 dpi, imagens duplicadas reaproveitadas) deixa o arquivo perto de 2 a 4 MB sem perda visível.
- **Contraste dentro de cartões escuros:** texto de apoio em cartão escuro usa tinta clara (já houve texto escuro invisível no cartão de tipografia).

## Conferência obrigatória antes de encerrar

- Renderizar as páginas do PDF (`pdftoppm`) e inspecionar visualmente capa, aberturas fotográficas, grade de logos, cores, tipografia e aplicações.
- Confirmar ausência de texto cortado, contraste baixo, logo invisível sobre fundo de mesma luminosidade ou imagem esticada.
- Regerar `Pacote de Logos - <Marca>.zip` e `Kit de Marca - <Marca>.zip` e garantir que o Brand Hub exiba o PDF diretamente na tela.
