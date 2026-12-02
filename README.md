# Brand Generator

Skill para criar ou refinar marcas, do naming e posicionamento ao manual de marca, pacote de logos e `DESIGN.md`. Inclui referências, modelos e scripts opcionais.

## Instalação

Coloque a pasta `brand-generator/` inteira no diretório de skills do projeto. Em Codex, use `.agents/skills/`. Em Claude Code, use `.claude/skills/`. Veja a [referência de instalação do Codex e Claude Code](https://developers.openai.com/api/reference/cli). Mantenha `SKILL.md`, `assets/`, `references/` e `scripts/` juntos.

Abra uma sessão no projeto e peça, por exemplo, “Use a Brand Generator para criar o posicionamento e a direção visual de uma cafeteria de bairro. Grave a entrega em `identidade/cafeteria/`.”

As instruções usam os arquivos de marca e a pasta de saída do seu projeto. Para rodar os comandos documentados com `./scripts/`, use a pasta da skill como diretório de execução e passe os caminhos dos arquivos da marca a partir dela.

## Recursos opcionais

- Os scripts usam Python 3.10+. O exportador por manifesto usa Pillow e CairoSVG. A paleta em PDF e o exportador legado usam Chrome ou Chromium, configurável via `CHROME_BIN`. A ferramenta de naming usa Bash e pode consultar serviços externos.
- Para gerar fotos, mockups ou PDFs, use as ferramentas disponíveis no seu ambiente. O script opcional de Gemini usa `GEMINI_API_KEY` e requer um modelo compatível escolhido com `--model`.
- O material de naming adaptado do projeto [Naming](https://github.com/glacierphonk/naming) mantém a [licença MIT original](brand-generator/references/naming/LICENSE).
