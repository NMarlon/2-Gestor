# Adendo ao relato — Ordem IF-20261222-008 — veredito do Fiscal (P-16 WebDAV na HostGator)

**Ordem:** IF-20261222-008 · **Relato:** `briefs/2026-12-22-p16-webdav-hostgator-relatorio.md` (registrado como `relato`; sha256 preservado, não editado).
**Fechamento:** `fechar --order IF-20261222-008` → Fiscal auditou em seguida.

## Veredito do Fiscal

- **seq:** 102 · **gravidade:** `leve` · **pausa:** `false` · **achados:** F3 (leve)
- **relatório:** `C:\MarlonScripts\2.3 - Fiscal\relatorios\2026-12-22T162008Z-IF-20261222-008.md`
- **Achado F3:** "brief de IF-20261222-008 registrado em 2026-12-22T15:36:36Z depois do primeiro commit (2026-12-22T15:17:30Z)".
- **nao_verificado:** `F11: repo sem remoto: C:\MarlonScripts\2.3 - Fiscal`
- **Teto:** `percentual_atual=11.0`, `consumo_dia_pp=3.0`, `projecao_fim=77.0`, sem gatilho (sem pausa). Modelos: free=41% deepseek_free=0% pago_flash=59% outros_pagos=0%.

## Causa medida do F3

O brief original da ordem foi registrado antes do commit dele (`1cf4cc0`, 15:17:30Z). A primeira execução do OpenCode foi morta pelo timeout do wrapper sem commit, e a retomada exigiu um segundo brief (`...-retomada.md`), registrado às 15:36:36Z — depois daquele commit. O Fiscal compara o brief mais recente com o primeiro commit, então o segundo evento `brief` gerou F3 leve, mesmo o conteúdo sendo só o registro da retomada. Não houve commit da ordem antes do primeiro brief.

## Correção enfileirada (plano ao MegaMan)

- Registrar o aprendizado E-068 no projeto (`DOCS/03-ERROS-E-APRENDIZADOS.md` do 2-Gestor): em retomada, não abrir segundo evento `brief` depois de commits já existentes; registrar a retomada no relato (ou fechar e abrir ordem nova de correção, como manda o pitfall do brief com erro) para não disparar F3.
- Nenhuma ação de correção de código é necessária: a entrega medida permanece válida (401/207, e2e 28/28, ciclo completo, site intacto). Reincidência da mesma checagem leve no P-16 escala para grave, então a regra acima vale para as próximas ordens do P-16.
