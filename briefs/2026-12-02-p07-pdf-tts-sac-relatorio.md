# 2026-12-02 · P-07 + máquina · Relatório — PDF TTS “Failed to load Python DLL” e Smart App Control

**Projeto / Frente:** P-07 Pathway PDF TTS (execução) + Smart App Control da máquina (política,

`Q-048`)

**Status:** CONCLUÍDO

**Resumo executivo:** o erro da imagem não é do app nem do SAC: o DEV abriu o exe da pasta de
**trabalho** do PyInstaller (`build\pdf_tts\`), que espera uma pasta `_internal\` inexistente ali.
O pacote correto é `dist\Pathway PDF TTS\Pathway PDF TTS.exe` (pythonw **assinado pela PSF**) e
foi medido hoje de ponta a ponta: `GET /` → 200 e `/api/health` → `{"ok":true,"app":
"pathway-pdf-tts","version":"0.3.1"}`. Sobre o SAC: ele estava enforcando às 12:00 e às 12:25
media **0x0 (desligado)** — o valor mudou entre as duas leituras e **não fui eu** quem alterou
(ou o DEV desligou no painel, ou o Windows desligou sozinho, como documentado para máquina de
desenvolvedor). Com o estado 0, um `.pyd` não assinado carregou no pacote e não houve evento de
bloqueio depois de 12:05.

**Limitações / Entraves / Pontos de atenção:** o pacote P-07 continua **não testado com SAC
enforcando**: a assinatura PSF cobre o runtime, mas não há prova com a política ligada (o aviso
segue no caderno). A pesquisa oficial diz que **não existe allowlist por app** — a saída do SAC é
desligar ou assinar o binário — e que, em builds recentes, ele pode ser **religado** pelo mesmo
painel (a irreversibilidade antiga não vale mais). Não determinei **quem** desligou o SAC. O
`.pyd` do SQLAlchemy no P-02 segue desativado (mitigação inócua; reverter só trocaria a economia
de CPU).

**Próximo passo:** o DEV abrir somente `dist\Pathway PDF TTS\Pathway PDF TTS.exe` (ou pedir um
atalho). Se quiser o SAC ligado de novo: Segurança do Windows → “Controle de aplicativo e
navegador” → “Controle inteligente de aplicativos” → Ligado. Nada bloqueado.

**Onde está registrado:** `DOCS/P-07-PDF-TTS/GESTOR.md` § “Sessão de 2026-12-02”; `Q-048` em
`DOCS/06-PERGUNTAS.md` (resolvida); este arquivo.

## Evidência (medida pelo gestor)

- PDF TTS, pacote `dist\Pathway PDF TTS\`: exe `Status: Valid`, signer `CN=Python Software
  Foundation`; `/api/health` → **200** `{"ok":true,...}`; `logs/launcher.log`:
  “servidor iniciado na porta 8765”; nenhum `launcher-error.log`.
- `pydantic_core._pydantic_core.cp311-win_amd64.pyd` → `Status: NotSigned`, carregado com sucesso
  no pacote (prova de que o SAC não está bloqueando binário sem assinatura nesta máquina hoje).
- `VerifiedAndReputablePolicyState`: `0x1` às ~12:00, `0x0` às ~12:25; CodeIntegrity sem eventos
  3077/3033/3118 depois de 12:05 (o último foi às 12:01:35, contra o exe de `build\pdf_tts\`).
- `build\pdf_tts\` contém o exe intermediário do PyInstaller (11.634.792 B) e **não** contém
  `_internal\`; `dist\Pathway PDF TTS\` contém runtime, `Lib`, `src`, FFmpeg e o exe assinado.
- Sem processos `Pathway*` residuais e porta 8765 livre (só `TIME_WAIT`) após os testes.

## Fontes da pesquisa (SAC)

- Microsoft Support — “Smart App Control Frequently Asked Questions”: sem allowlist por app;
  desligar/religar sem reinstalação em atualizações recentes.
- Microsoft Learn — “App Control for Business”: `VerifiedAndReputablePolicyState` (0=Off, 1=Enforce,
  2=Evaluation) e o comportamento de desligar sozinho em máquina de desenvolvedor.
- Microsoft Learn — “Test your app with Smart App Control”: a troca de modo pelo painel é one-way
  exceto a partir de Evaluation; o caminho por registro é documentado só para teste.
