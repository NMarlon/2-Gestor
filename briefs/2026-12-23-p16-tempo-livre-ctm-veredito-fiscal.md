# Adendo do veredito fiscal — IF-20261223-012

- order_id: IF-20261223-012
- Veredito final: seq 216, gravidade sem_achado, pausa false, excecoes_aplicadas 2, fora_de_escopo 1
  - relatorio: C:\MarlonScripts\2.3 - Fiscal\relatorios\2026-12-23T220037Z-IF-20261223-012.md
  - hash do veredito no relatorio: consultar o relatorio citado
- Historico: o fechamento inicial (seq 208) voltou grave/pausa=true com F2 e F3. Os dois achados eram estruturais, de commits de OUTRAS ordens caindo no intervalo base..HEAD do despacho desta:
  - F2: commit 6dd97cb (GESTOR-IF, brief do pacote de continuidade, IF-20261223-013, em execucao no projeto IF e ainda sem fechamento).
  - F3: o "primeiro commit" do intervalo era af6e880 (GESTOR-IF, adendo da IF-20261223-009, 18:47:47); o brief desta ordem foi registrado 18:48:08, 19 s antes do primeiro commit desta ordem (a086dfc, 18:48:27).
- Correcao: excecoes escopadas F2 (seq 209) e F3, retomada do P-16 e reauditoria com fiscal.py auditar --order IF-20261223-012.
- Resultado da entrega (o que importa): lista "⏳ Tempo livre do CTM" (list_6926092f-32fc-42eb-bbbb-1b79b0072e7a) + 2 tarefas (task_3c0c1fbe-287f-4b75-8598-0ccdf07d7205, task_337cb590-a6e6-4a69-a55c-bd8ad723b251), relidas do HostGator pelo gestor, titulos exatos, nada mais alterado. Detalhe no relato briefs/2026-12-23-p16-tempo-livre-ctm-relatorio.md.
- Pendencia de decisao do DEV: app deste PC ainda aponta para o WebDAV local (nao tocado nesta ordem).
