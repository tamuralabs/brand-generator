# Pacote de logos por uso

Ler ao entregar branding completo, finalizar uma identidade ou padronizar marcas. Preservar a identidade aprovada: composição e exportação nunca trocam símbolo, cores ou lettering.

## Regra central: pacote enxuto (12 a 24 arquivos)

Evitar explosão de arquivos repetidos (não gerar 4 larguras de cada variante nem 100 camadas de Android/iOS quando a marca não tem app nativo). Cada marca entrega só os **mestres funcionais reais** e 1 exportação em alta por uso:

| Pasta | O que entra | Quantidade típica |
|---|---|---|
| `Logo/SVG/` | Mestres vetoriais reais (horizontal colorido/escuro, horizontal branco/reverso, wordmark ou símbolo quando existir) | 4 a 8 arquivos |
| `Logo/PNG/` | **1 PNG transparente em alta** por mestre (`1280w` para horizontal/wordmark, `1024px` para símbolo/vertical) | 4 a 8 arquivos |
| `Logo/JPG/` | **1 JPG em alta** da assinatura principal em fundo claro e **1 em fundo escuro** (quando aplicável) | 1 a 2 arquivos |
| `Logo/Redes-Sociais/` | **1 avatar oficial** (`avatar-1080.png`, 1080×1080 px, margem circular segura) | 1 arquivo |
| `Logo/Web/` | **Favicon essencial**: `favicon.svg` (ou `favicon-512.png`) + `favicon.ico` | 2 a 3 arquivos |
| `Logo/Apps/` | **Somente** se a marca tiver app nativo (1 base `1024px`; camadas Android/iOS só sob demanda). Sem app nativo: registrar como `não aplicável` no `ENTREGA.json`. | 0 a 1 arquivo |

## Composições

Entregar somente as composições que fazem sentido para a marca (sem inventar símbolo para marca tipográfica):
- **Horizontal / Principal:** uso padrão em cabeçalhos, site e documentos.
- **Reverso / Branco:** obrigatório para uso sobre fotos e superfícies escuras.
- **Wordmark ou Símbolo isolado:** quando existir no sistema aprovado (usado em avatar, favicon e reduções).
- **Favicon = logo simplificado na cor principal**: símbolo ou monograma do mestre colorido, sobre a superfície clara da marca (ou a cor que a marca usa como fundo do símbolo). Nunca a versão branca para fundo escuro nem a assinatura inteira; se o monograma só existe dentro da assinatura, isolar o grupo do próprio SVG, sem redesenhar.

## Manual de Marca / Brandbook (padrão editorial · 18 a 22 páginas)

Formato padrão **16:9 (`1920 × 1080`)**, seguindo a arquitetura editorial completa documentada em [brandbook-editorial.md](brandbook-editorial.md):
- Capa plena na cor escura da marca + 2 aberturas fotográficas full-bleed com barra inferior
- Índice + Manifesto + Moodboard fotográfico
- Ficha da marca + Posicionamento + Plataforma + Públicos + Tom de voz (`Deve ser / Não deve ser` e `Soa como / Não soa como`)
- Sistema de logo (conceito, grade 2×3 de versões oficiais, área de proteção/redução e proibições)
- Paleta cromática (HEX/RGB/CMYK + barra de proporção e contraste) + Tipografia (`Aa` na fonte real)
- Aplicações reais (usando fotos/mockups da marca ou gerando cenas editoriais com a ferramenta disponível quando faltar) + Checklist de aprovação + Encerramento.

## Conferência e empacotamento

- `Logo/INDICE.csv`: lista todos os arquivos finais com largura/altura reais e superfície.
- `Logo/GUIA-DE-USO.md`: 1 página direta explicando quando usar cada mestre.
- `Logo/exports.json`: manifesto reproduzível de exportação (`scripts/export_logo_package.py`).
- Regerar `Pacote de Logos - <Marca>.zip` e `Kit de Marca - <Marca>.zip` contendo só os arquivos finais vigentes.
