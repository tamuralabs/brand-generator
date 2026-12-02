# Assets, aplicações e brandbook

## Assets finais

### Ilustração e grafismos

Quando previstos, definir silhueta, traço, textura, cor, temas e regras de variação. Produzir os assets acordados em formato utilizável. Em padrões, incluir módulo repetível e demonstração do rapport; em selos, hierarquia e redução específica.

Registrar a direção no arquivo pertinente e prompts de geração em inglês, quando usados. Distinguir asset final, imagem conceitual e referência de terceiro. Não exigir quatro ilustrações quando a linguagem da marca é tipográfica ou fotográfica.

### Fotografia

Especificar luz, enquadramento, distância, gesto, cenário, presença de pessoas, relação com produto, materiais e tratamento. Exemplos precisam demonstrar o direcionamento. Não aplicar uma mesma iluminação cinematográfica a todas as marcas.

### Aplicações que comprovam o sistema

Escolher pelo negócio e pelo canal: embalagem, etiqueta, catálogo, informação de serviço, fachada, tela, uniforme ou outra superfície pertinente. Normalmente comparar um uso expressivo, um reduzido e um informativo, se previstos no escopo. Não produzir camiseta e outdoor só por costume.

Cada peça usa conteúdo plausível e voz da marca. Informações técnicas, dimensões, benefícios e alegações precisam de fonte ou identificação como simulação. Preservar o desenho do produto real; cenário atraente não compensa produto ou logo alterado.

Para embalagem, considerar a função de cada face, sequência de abertura e leitura no ponto de venda. Distinguir mockup de arquivo técnico com faca validada. Para portfólio, mostrar como variantes coordenam sem criar linhas de negócio não solicitadas.

### Produção das imagens

1. Compor a arte plana com precisão, incluindo assinatura, conteúdo e relações de cor.
2. Escolher representação coerente: fotografia, mockup físico, diagrama ou composição editorial. A fotografia não é obrigatória para toda aplicação.
3. Quando gerar cena, usar ferramenta incluída na conta disponível na sessão. Passar a arte como referência e instruir preservação de logo, letras e geometria. Usar `ai-picture` para direção fotográfica detalhada quando necessário.
4. Inspecionar visualmente arte e cena. Corrigir deformação, texto trocado, cores desviadas ou produto incompatível. Para editar imagem gerada, usar a ferramenta de edição aplicável da sessão; composição técnica de arte plana não exige gerar tudo por IA.
5. Se a ferramenta falhar, evitar tentativas indefinidas. Resolver pelo meio disponível dentro do escopo e identificar a limitação real; não trocar silenciosamente para API externa paga.

`gen_mockup.py` é um helper legado de Gemini, não requisito deste fluxo. Usá-lo somente com escolha da ferramenta autorizada e API/modelo atuais verificados. Não presumir disponibilidade de chave pela execução anterior.

## Paleta PDF

O resumo de cores mostra swatches, papéis, códigos pertinentes e combinações. O layout deve acomodar o sistema real, incluindo paleta curta ou famílias extensas.

```bash
python3 ./scripts/palette_pdf.py <marca> <pasta>/Cores/ --colors <caminho-colors.json>
```

O helper aceita objetos `{name, hex, rgb, cmyk, pantone, role}` e papéis `principal`, `secundaria`, `fundo`, `escura`, `realce`. É opcional: adaptar a composição quando os papéis não representarem a paleta. O script escolhe texto por uma aproximação de luminância, que não substitui o cálculo de contraste. Campos não verificados não devem ser preenchidos por aparência de completude.

## Brandbook: demonstrar e ensinar

A narrativa mostra primeiro a marca em funcionamento e depois explica como reproduzi-la. A sequência é escolhida conforme público e propósito do livro. Cobrir os conteúdos necessários, com profundidade proporcional:

| Conteúdo | O que a página deve demonstrar |
|---|---|
| Abertura | Identidade e experiência numa aplicação forte. |
| Ideia e posicionamento | Território, promessa e ligação com a linguagem. |
| Público e voz | Situações concretas e exemplos úteis. |
| Direção de arte | Referências editadas e traduções em desenho, composição e imagem. |
| Assinaturas | Versões existentes, papéis, proteção, mínimos e usos incorretos. |
| Cores | Hierarquia, combinações, contraste e códigos necessários. |
| Tipografia | Funções, hierarquia e specimens com texto real. |
| Sistema de apoio | Regras e variações dos ativos que fazem parte da marca. |
| Aplicações | Uso com conteúdo, escalas e necessidades diferentes. |
| Operação | Local dos arquivos, licença/acesso de fontes e regras para novas peças. |

Manifesto, nota do autor, arquétipos e créditos entram quando úteis. Não preencher páginas com explicações genéricas do que é branding. Não confundir mais páginas com mais qualidade.

### Direção editorial

O manual é uma peça da própria marca. Escolher fontes, grid, margens, alinhamentos, cor, proporções e ritmo a partir da direção. Alternar demonstração ampla, detalhe técnico e texto quando isso ajudar a leitura.

Evitar uma sequência inteira de cards idênticos ou texto em duas colunas por inércia. Uma imagem pode ocupar a página; um detalhe pode exigir aproximação; uma regra pode pedir comparação de certo e errado. Elementos de navegação são discretos e compatíveis com a marca, sem formato fixo.

### HTML e PDF

O arquivo `assets/manual-template.html` oferece layouts opcionais e paginação. Ajustar os tokens, adicionar fontes locais e substituir o conteúdo de exemplo. Não publicar o template como identidade final.

```bash
google-chrome --headless --no-sandbox --no-pdf-header-footer --print-to-pdf='<destino>/Manual de Marca - <Marca>.pdf' <caminho-absoluto>/manual.html
```

Em 1920 × 1080 px, o PDF normalmente tem páginas de 1440 × 810 pt. Outros formatos são permitidos. Conferir fontes, imagens e overflow antes de exportar; validar o PDF real com `pdfinfo` e páginas rasterizadas. Inspecionar o conjunto em miniaturas e cada layout distinto em tamanho de leitura.

O uso de `overflow: hidden` na página pode esconder conteúdo excedente, portanto ausência de barra de rolagem não comprova que o texto cabe. CSS com perspectiva também pode divergir entre captura e PDF; revisar a exportação efetiva.

### Correspondência com os arquivos

Toda assinatura e todo grafismo apresentado como final deve existir na entrega. Paleta, nomes, papéis de fonte, proibições e aplicações devem concordar entre manual, DESIGN.md e assets. Corrigir o mestre antes de atualizar derivados; não retocar apenas o mockup para esconder um defeito.

Prosa de manual deve orientar decisões em PT-BR claro, com acentuação correta. Revisar com `avoid-ai-writing`; preservar citações literais quando necessárias.
