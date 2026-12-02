# Identidade: desenho e regras de uso

Partir da ideia e da direção definidas em [concept-art-direction.md](concept-art-direction.md). Desenvolver assinatura, cor, tipografia e apoios como conjunto; nenhuma dessas decisões se resolve só por categoria ou adjetivo de personalidade.

## Assinatura visual

Escolher a arquitetura necessária: wordmark, letra proprietária, símbolo, monograma, selo ou combinação. Uma marca pode nascer de uma letra e dispensar ícone independente. Metáfora dupla é uma possibilidade, não superior por definição.

Conferir massa, silhueta, eixo, espaço negativo, relação entre letras e integração do descritor. Trabalhar kerning, curvas e compensações ópticas. Fonte digitada sem avaliação não equivale a lettering final.

Grid é útil para sistemas geométricos e módulos repetíveis. Desenho orgânico pode usar curvas Bézier e correções ópticas; não obrigar todo contorno a ser arco de círculo. O grid deve organizar o desenho, sem servir de justificativa decorativa posterior.

### Mestres e versões

- Entregar SVGs limpos, com `viewBox` adequado, sem clipping acidental nem dependência de fonte instalada no logo. Converter letras em paths ou entregar lettering vetorial autoral.
- Preservar a versão colorida aprovada e construir mono escura e reversa coerentes. Não substituir um logo de duas cores por um mestre de uma cor para caber no script.
- Criar as composições necessárias ao uso: horizontal, vertical com nome abaixo, compacta quando pertinente, nome e símbolo isolados. Ao finalizar o pacote ou ampliar versões para redes/apps, seguir [logo-package.md](logo-package.md). Evitar variantes cosméticas; uma solicitação de todas as versões exige os arquivos funcionais, não só uma prancha.
- Definir área de proteção por uma medida da própria assinatura, conferida em composição. Redução mínima resulta do teste da versão, incluindo descritor e contraformas; informar largura ou altura para evitar ambiguidade.
- Testar a versão pequena no uso real. Para favicon, inspecionar 16/32/48 px e simplificar se necessário. Não exigir que um wordmark inteiro seja legível a 16 px.
- Mostrar usos incorretos que de fato ameaçam essa identidade: deformação, recoloração indevida, redigitação, recomposição, perda de detalhe ou falta de contraste. Não proibir um recurso que o sistema aprovado usa.

### Export por uso e compatibilidade

Para matrizes de composições, cores e dimensões, preferir `export_logo_package.py` conforme [logo-package.md](logo-package.md). Os mestres já devem estar preparados em cada variante; o exportador não deve inferir recoloração de uma identidade multicolorida.

### Export com o helper legado

`export_logo_variants.py` lê `Logo/SVG/logo_*.svg`. O mapeamento legado é `logo_1` principal, `logo_2` secundária, `logo_3` wordmark e `logo_4` símbolo; arquivos extras mantêm seu nome. Usar apenas as versões existentes.

```bash
python3 ./scripts/export_logo_variants.py <pasta-Logo> --brand '#HEX' --dark '#HEX' --light '#HEX'
```

O script troca cores por ocorrência textual e produz PNG/JPG. Ele não interpreta automaticamente todos os fills, strokes, gradientes ou mestres multicoloridos. Quando preciso, exportar esses mestres separadamente e conferir as variantes; `--misuse` gera apenas alguns exemplos genéricos. Inspecionar a versão colorida, a reversa e cada arquitetura necessária após exportar.

## Cor em uso

**Paleta inicial: duas cores de base e uma de destaque.** As duas cores de base fazem superfície, texto e assinatura (ex.: claro + escuro); a cor de destaque marca uma coisa só por peça (índice, botão, palavra ou traço) e ocupa no máximo cerca de 10% da área. Exemplo neutro: off-white #F7F5F0 + grafite #1C1C1C, destaque laranja #E4572E. Derivados funcionais (tom do destaque que funcione sobre o fundo escuro, cinza de legenda) entram só quando o contraste exigir e ficam registrados como derivados, sem virar uma quarta cor de marca. Usar outra estrutura só quando ele pedir ou quando a marca já tiver paleta aprovada diferente (refinamento preserva a paleta existente).

Escolher a quantidade mínima que sustenta a linguagem, incluindo famílias ou extensões quando úteis. Organizar papéis: reconhecimento, superfícies, texto, apoios e acentos. Branco e preto podem fazer parte da marca. Nome conceitual de cor ajuda quando tem sentido, mas não torna um tom exclusivo.

Mostrar paleta em composições reais, com proporção de áreas, combinação clara/escura e contextos expressivo e informativo. Percentuais são referência de equilíbrio, não contagem obrigatória por peça. Distinguir cores institucionais de variações de produto ou coleção.

Registrar HEX e RGB exatos. Quando houver impresso, incluir CMYK com perfil/processo se conhecido; conversão estimada deve ser marcada e validada em prova física. Pantone apenas com correspondência consultada em fonte confiável, identificando biblioteca e suporte. Sem fonte, registrar que não foi especificado; não inventar aproximação de memória.

Calcular contraste dos pares reais de texto e superfície com `scripts/check_contrast.py` desta skill, distinguindo texto normal (4,5:1) e grande (3:1). Mostrar pares permitidos, restritos e alternativas. Cor da assinatura pode permanecer enquanto texto de informação usa outro par aprovado. Sobre fotografia, revisar a área efetiva do texto; swatch isolado não comprova leitura.

## Tipografia por função

Distinguir quando necessário:

1. **Assinatura:** desenho proprietário ou fonte adaptada que compõe o logo.
2. **Expressão:** títulos, nomes ou frases que precisam carregar personalidade.
3. **Informação:** descritores, textos, legendas, números e interface.

Uma família pode cobrir vários papéis. Se houver combinação, julgar desenho, largura, contraste, x-height, ritmo e interação, além de “serif + sans”. Uma fonte expressiva pode ficar restrita ao logo; não forçar sua presença no restante. Evitar seleção automática por lista de fontes da moda ou proibição universal de uma família.

Renderizar nome da marca, frase real, números e palavras acentuadas. Verificar glifos, pesos, estilos e scripts necessários no arquivo, não só no nome comercial. Não presumir que todos os pesos modificam o mesmo alfabeto.

Priorizar fontes gratuitas adequadas, com licença verificada. Baixar arquivos reais e incluir licença quando redistribuição permitir. O helper `fetch_font.py` pode retornar WOFF2 e apenas parte dos estilos solicitados: conferir o que chegou. Arquivo grande não comprova que é fonte válida. Em fonte licenciada não redistribuível, informar origem e acesso necessários; não entregar arquivo ilegal nem trocar a escolha aprovada silenciosamente.

Definir hierarquia em tamanhos de uso, com peso, entrelinha, espaçamento e capitalização. Registrar fallbacks para os canais pertinentes. Converter a hierarquia para os tokens canônicos no DESIGN.md quando esse arquivo fizer parte da entrega.

## Apoios e composição

Documentar a função de cada padrão, selo, ícone, ilustração ou tratamento de imagem. Mostrar desenho e aplicação; não encerrar a identidade após logo e swatches.

Se houver módulo, definir operações e limites. Se houver ilustração, conferir família e invariantes. Em todos os casos, estabelecer relação com as letras e o espaço: escala, recorte, alinhamento, densidade, margens e prioridade. Fazer peças diferentes que compartilham a linguagem sem repetir a mesma composição.
