# 03 — Catálogo de análises e metodologia de IA

> **Status:** rascunho de planejamento, 2026-12-06. Nada aqui foi implementado.
> Custos e receita ficam em `05-MONETIZACAO.md`; este documento é sobre **o que** analisar
> e **como** analisar sem inventar.
> Árvore de referência: ~1.019 indivíduos, 175 famílias, 9.021 URLs do FamilySearch,
> 149 pessoas sem pais.

---

## 1. Princípios

1. **Determinístico primeiro, IA depois.** Contagem, data impossível, ciclo, duplicata
   exata e lacuna se resolvem com código — custo zero de token e resultado reproduzível.
   A IA entra onde há linguagem, contexto, hipótese e narrativa.
2. **Evidência acima de opinião.** Toda conclusão aponta para o fato, a fonte e o grau de
   confiança. "Provável" não é "confirmado".
3. **Nunca inventar registro.** A IA pode dizer onde procurar; não pode dizer que achou.
   Se não há fonte, a resposta é "não encontrado", não uma história plausível.
4. **Hipótese é rotulada.** Candidato a pai, nome variante, migração provável: tudo com
   etiqueta de hipótese e o que seria necessário para confirmar.
5. **Cache e incremental.** Análise de pessoa não muda se os dados dela não mudaram.
   Reanalisar só o que mudou; marcar `analysis_version` e `input_hash`.
6. **Privacidade por padrão.** Pessoas vivas mascaradas; análise local quando possível;
   IA em nuvem só com consentimento explícito e envio mínimo necessário.
7. **Medir a própria qualidade.** Um conjunto de árvores de teste com erros plantados
   (golden set) para medir precisão e recall de cada check e de cada análise de IA.

---

## 2. Camadas

| Camada | O que faz | Onde roda | Custo | Determinística? |
|---|---|---|---|---|
| **0 — Inventário** | Contagens, listas, índices, completude | Local | Zero | Sim |
| **1 — Diagnóstico** | Erros, inconsistências, duplicatas, lacunas | Local | Zero | Sim |
| **2 — Priorização** | Fila de pesquisa, dificuldade, "Jenga" | Local + regras | Baixo | Híbrida |
| **3 — Análise de IA** | Dossiê, contexto, hipóteses, plano de pesquisa | Nuvem ou local | Tokens | Não |
| **4 — Narrativa** | Biografia, linha do tempo, livro, mapa | Local + IA | Tokens | Não |
| **5 — Pesquisa assistida** | Busca em fontes abertas, transcrição, tradução | Nuvem | Tokens | Não |

---

## 3. Catálogo determinístico (sem IA — custo zero)

### 3.1 Integridade do arquivo GEDCOM

| ID | Check | O que detecta | Severidade |
|---|---|---|---|
| F-01 | Estrutura | linha malformada, nível inválido, tag desconhecida | Alta |
| F-02 | Referências órfãs | `FAMC`/`FAMS` apontando para família inexistente | Alta |
| F-03 | IDs duplicados | dois registros com o mesmo `@I…@` | Alta |
| F-04 | Encoding | charset, acentos corrompidos, BOM, CRLF | Média |
| F-05 | Versão | GEDCOM 5.5 vs 7.0, `GEDZIP`, mídia embutida | Baixa |
| F-06 | Datas inválidas | formato impossível, dia 31 em mês de 30, ano fora de faixa | Alta |
| F-07 | Placeholders | "N/A", "unknown", "?", "—", campos vazios com valor | Média |

### 3.2 Pessoas e fatos

| ID | Check | O que detecta | Severidade |
|---|---|---|---|
| P-01 | Nome ausente | pessoa sem nome ou só com sobrenome | Alta |
| P-02 | Sexo ausente | `SEX` vazio ou inválido | Média |
| P-03 | Sem eventos | pessoa sem nascimento, óbito, batismo, casamento ou residência | Média |
| P-04 | Só ano | todos os eventos com precisão de ano | Baixa |
| P-05 | Datas impossíveis | óbito antes do nascimento; sepultamento antes do óbito; batismo antes do nascimento; casamento antes do nascimento | Alta |
| P-06 | Idade impossível | vida > 110 anos; mãe < 12 ou > 60 no parto; pai < 13 ou > 75 | Alta |
| P-07 | Idade suspeita | mãe < 15 ou > 50; pai < 16 ou > 70; casamento < 14 ou > 80 | Média |
| P-08 | Evento após óbito | qualquer evento (exceto sepultamento) depois da morte | Alta |
| P-09 | Filho após morte do pai | nascimento > 9 meses após óbito do pai | Média |
| P-10 | Filho após morte da mãe | nascimento após óbito da mãe | Alta |
| P-11 | Irmãos impossíveis | dois filhos da mesma mãe com < 9 meses de diferença (sem gêmeos) | Média |
| P-12 | Ordem de eventos | casamento antes do nascimento, óbito antes do batismo, etc. | Alta |
| P-13 | Idade no casamento | < 12 ou > 80 | Média |
| P-14 | Profissão/causa | campo vazio, inconsistente ou anacrônico | Baixa |
| P-15 | Notas órfãs | nota sem pessoa, nota duplicada, nota gigante | Baixa |

### 3.3 Famílias e relações

| ID | Check | O que detecta | Severidade |
|---|---|---|---|
| R-01 | Família vazia | `FAM` sem marido, mulher ou filhos | Média |
| R-02 | Dupla função | mesma pessoa como marido e mulher na mesma família | Alta |
| R-03 | Múltiplos `FAMC` | pessoa com mais de uma família como filho (biológica/adotiva) | Média |
| R-04 | Ciclo de ancestralidade | pessoa é seu próprio ancestral (direta ou indiretamente) | Alta |
| R-05 | Casamento entre parentes | cônjuges com ancestral comum próximo | Média |
| R-06 | Filhos duplicados | mesmo filho em duas famílias, ou duas famílias idênticas | Alta |
| R-07 | Spouse duplicado | mesma pessoa casada duas vezes com o mesmo cônjuge | Média |
| R-08 | Geração faltante | salto de geração (avô listado como pai, etc.) | Média |
| R-09 | Órfão de estrutura | pessoa sem `FAMC` e sem `FAMS`, isolada | Baixa |
| R-10 | Componentes desconexos | grupos de pessoas sem ligação com a árvore principal | Média |

### 3.4 Nomes

| ID | Check | O que detecta | Severidade |
|---|---|---|---|
| N-01 | Sobrenome ausente | pessoa sem sobrenome | Média |
| N-02 | Caixa | nome todo em maiúsculas/minúsculas | Baixa |
| N-03 | Caracteres | símbolos, números, espaços duplos, acentos inconsistentes | Baixa |
| N-04 | Variantes | sobrenomes com grafias diferentes (Silva/Sylva, Oliveira/Oliveira) | Média |
| N-05 | Patronímico | padrões "Filho", "Neto", "Júnior" sem ligação | Baixa |
| N-06 | Nome repetido | mesmo nome completo em pessoas diferentes na mesma família | Média |
| N-07 | Ordem | nome/sobrenome invertidos em relação ao padrão da árvore | Baixa |
| N-08 | Apelidos | `NICK`/`AKA` sem uso, ou nome alternativo não indexado | Baixa |

### 3.5 Lugares

| ID | Check | O que detecta | Severidade |
|---|---|---|---|
| L-01 | Lugar ausente | evento sem `PLAC` | Média |
| L-02 | Hierarquia | cidade sem estado/país, país inexistente, nível trocado | Média |
| L-03 | Grafia | mesmo lugar com grafias diferentes | Média |
| L-04 | Nome histórico | lugar com nome atual em período anterior | Baixa |
| L-05 | Coordenadas | ausente, fora do país, invertida (lat/lon) | Baixa |
| L-06 | Migração improvável | salto incompatível com a época e a distância | Baixa |
| L-07 | Lugar×evento | nascimento em lugar que não existia na data | Média |

### 3.6 Fontes e evidências

| ID | Check | O que detecta | Severidade |
|---|---|---|---|
| S-01 | Pessoa sem fonte | nenhuma `SOUR` ligada à pessoa | Alta |
| S-02 | Fato sem fonte | evento sem citação | Média |
| S-03 | Fonte sem citação | `SOUR` sem `PAGE`/`QUAY` | Média |
| S-04 | URL duplicada | mesma URL em várias fontes | Baixa |
| S-05 | URL quebrada | link que não responde (opcional, requer rede) | Baixa |
| S-06 | Qualidade | distribuição de `QUAY` (0–3) por pessoa/ramo | Média |
| S-07 | Tipo de fonte | original, derivada, authored, unclear | Média |
| S-08 | Fonte não usada | fonte no catálogo sem vínculo com pessoa | Baixa |
| S-09 | Fonte conflitante | duas fontes com dados diferentes para o mesmo fato | Alta |

### 3.7 Estrutura da árvore

| ID | Check | O que detecta | Severidade |
|---|---|---|---|
| T-01 | Profundidade | gerações por ramo; ramo raso | Baixa |
| T-02 | Completude | % de pessoas com pais, avós, bisavós | Baixa |
| T-03 | Colapso | mesmo ancestral em vários caminhos (pedigree collapse) | Média |
| T-04 | Endogamia | sobrenomes/lugares repetidos em excesso | Baixa |
| T-05 | Ramo isolado | ramo inteiro sem fontes ou sem datas | Média |
| T-06 | Tamanho | pessoas por família, filhos por casal | Baixa |
| T-07 | Lacuna geracional | geração inteira ausente entre duas gerações | Média |
| T-08 | Duplicata de ramo | duas cópias da mesma família em ramos diferentes | Alta |

### 3.8 Privacidade

| ID | Check | O que detecta | Severidade |
|---|---|---|---|
| V-01 | Vivo provável | sem óbito e nascimento há menos de 110 anos | Alta |
| V-02 | Dados sensíveis | notas com saúde, religião, adoção, violência | Alta |
| V-03 | Menor | pessoa nascida há menos de 18 anos | Alta |
| V-04 | Exportação | o que sai no PDF/exportação e o que fica mascarado | Alta |

---

## 4. Catálogo com IA

> Cada análise recebe um recorte da árvore, não a árvore inteira. O recorte é montado por
> código (pessoa + pais + cônjuges + filhos + fontes + contexto de lugar), para reduzir
> token e melhorar a resposta.

| ID | Análise | Pergunta que responde | Entrada | Saída | Custo | Confiança |
|---|---|---|---|---|---|---|
| A-01 | Dossiê da pessoa | "Quem foi, o que sabemos, o que falta?" | pessoa + família + fontes | narrativa + qualidade + dificuldade + próximos passos | Médio | Alta |
| A-02 | Explicar contradição | "Por que essas datas não batem?" | fatos conflitantes + fontes | hipóteses ranqueadas + o que confirmaria | Baixo | Alta |
| A-03 | Plano de pesquisa | "Onde procuro os pais desta pessoa?" | pessoa + época + lugar | lista de registros, arquivos, janelas de ano | Médio | Alta |
| A-04 | Contexto histórico | "O que acontecia nessa cidade em 1850?" | lugar + período | história local, registros disponíveis, migração | Médio | Média |
| A-05 | Análise de nome | "Que variantes desse nome devo buscar?" | nome + região + época | variantes, origem, estratégia de busca | Baixo | Média |
| A-06 | Hipótese de pais | "Quem pode ser o pai?" | pessoa + candidatos + geografia | candidatos com evidência e confiança | Alto | Baixa |
| A-07 | Hipótese de cônjuge | "Com quem essa pessoa casou?" | pessoa + famílias próximas | candidatos + evidência | Alto | Baixa |
| A-08 | Leitura de fonte | "O que esta fonte prova?" | citação + texto | tipo, confiabilidade, o que prova e o que não prova | Baixo | Alta |
| A-09 | Priorização "Jenga" | "Qual peça sai mais fácil?" | árvore + regras de registros | fila ordenada por chance × custo | Médio | Média |
| A-10 | Comparação de versões | "O que mudou entre exports?" | dois GEDCOM/JSON | diff semântico + o que priorizar | Baixo | Alta |
| A-11 | Detecção semântica | "O que o código não vê?" | árvore + lugares | anacronismos, migrações impossíveis, padrões estranhos | Médio | Média |
| A-12 | Biografia | "Conte a história dela." | pessoa + contexto | texto citado, linha do tempo, família | Médio | Alta |
| A-13 | Livro da família | "Transforme a árvore em um livro." | ramo + escolhas | capítulos, fotos, mapas, fontes | Alto | Alta |
| A-14 | Chat com a árvore | "Quem veio de Portugal?" | pergunta + índice | resposta com citações e links | Baixo | Alta |
| A-15 | Perguntas para parentes | "O que perguntar aos vivos?" | pessoa + lacunas | roteiro de entrevista | Baixo | Média |
| A-16 | Explicação para leigo | "Por que é difícil achar?" | pessoa + contexto | explicação simples + analogia | Baixo | Alta |
| A-17 | Relatório de qualidade | "Como está minha árvore?" | diagnóstico | resumo executivo + top 10 correções | Baixo | Alta |
| A-18 | Plano por ramo | "Por onde começo o ramo materno?" | ramo + lacunas | plano faseado + metas | Médio | Média |
| A-19 | Transcrição/tradução | "O que diz este registro?" | imagem/PDF | transcrição + tradução + campos extraídos | Alto | Média |
| A-20 | Agrupamento | "Quais famílias são a mesma?" | árvore | clusters + evidência | Médio | Média |

---

## 5. Botões de uma tecla (ações que o usuário vê)

1. **Detectar erros** — roda todos os checks determinísticos; mostra lista por severidade.
2. **Detectar duplicatas** — exact + fuzzy; mostra pares com evidência e botão "não é duplicata".
3. **Analisar esta pessoa** — dossiê + sugestões (A-01, A-03).
4. **Explicar esta contradição** — A-02.
5. **Sugerir pais** — A-06 com candidatos e confiança.
6. **Gerar plano de pesquisa** — A-03/A-09.
7. **Comparar com versão anterior** — A-10.
8. **Gerar biografia** — A-12.
9. **Perguntar à árvore** — A-14.
10. **Exportar relatório** — PDF/HTML com o que foi encontrado.
11. **Revisar pessoas vivas** — V-01..V-04 + máscara.
12. **Atualizar análise** — reanalisa só o que mudou.

---

## 6. Metodologia de análise (genealogia, não só LLM)

O padrão da área é o **Genealogical Proof Standard** (GPS), em cinco partes:

1. **Pesquisa razoavelmente exaustiva** — não concluir com uma fonte só.
2. **Citação completa de cada fonte** — quem, o quê, quando, onde, onde está.
3. **Análise e correlação** — comparar fontes, não só acumular.
4. **Resolução de conflitos** — explicar por que uma versão prevalece.
5. **Conclusão escrita e fundamentada** — com o grau de certeza.

O app deve **ensinar** isso ao usuário, não só dar respostas. Cada análise de IA carrega:
- fatos usados (com IDs e fontes);
- o que é evidência direta, indireta ou negativa;
- o que é hipótese;
- o que falta para confirmar;
- o próximo passo mais barato.

**Níveis de confiança:** confirmado (fonte original + consistente) · provável (fonte
derivada + consistente) · possível (indício, sem fonte direta) · hipótese (padrão, sem
evidência) · desconhecido.

---

## 7. Schema de saída (por análise)

```json
{
  "id": "A-01:I500079",
  "tipo": "dossie_pessoa",
  "versao_schema": 3,
  "input_hash": "sha256:...",
  "gerado_em": "2026-12-06T13:00:00-03:00",
  "modelo": "provedor/modelo",
  "pessoa_id": "I500079",
  "resumo": "texto curto",
  "fatos": [
    {"tipo": "nascimento", "data": "~1816", "local": "Campo Largo/PR", "fonte_ids": ["S1"]}
  ],
  "evidencia": {
    "direta": ["..."],
    "indireta": ["..."],
    "negativa": ["..."]
  },
  "contradicoes": [
    {"fatos": ["F1", "F2"], "explicacao": "...", "confianca": "possivel"}
  ],
  "hipoteses": [
    {"descricao": "...", "confianca": "hipotese", "o_que_confirmaria": "..."}
  ],
  "proximos_passos": [
    {"acao": "...", "arquivo": "...", "janela": "1810-1825", "custo": "baixo"}
  ],
  "confianca_geral": "possivel",
  "nao_testado": ["..."]
}
```

**Regras do schema:** todo fato referencia `fonte_ids`; toda hipótese tem
`o_que_confirmaria`; toda saída tem `nao_testado`; nada de campo vazio inventado.

---

## 8. Guardrails da IA

1. **Sem record invention.** Se a IA não tem o registro, ela não descreve o conteúdo dele.
2. **Citação obrigatória.** Afirmação sem fonte é marcada como hipótese.
3. **Recorte mínimo.** Enviar só o necessário (privacidade + custo).
4. **Pessoas vivas.** Mascarar nome/dados ou exigir confirmação; nunca enviar à nuvem por
   padrão.
5. **Idempotência.** Mesmo `input_hash` → mesma análise cacheada; não reescrever.
6. **Versionamento.** Nova análise não apaga a anterior; incrementa `analysis_version`.
7. **Avaliação.** Golden set com erros plantados; medir precisão/recall antes de cada release.
8. **Limite de custo.** Teto por usuário/dia e por análise; se estourar, parar e explicar.

---

## 9. Roteamento de modelos e custo (qualitativo até a pesquisa de preços)

| Tarefa | Modelo sugerido | Por quê |
|---|---|---|
| Classificar/extrair campo | modelo pequeno/barato | volume alto, resposta curta |
| Dossiê, plano, contexto | modelo médio | equilíbrio qualidade/custo |
| Hipótese difícil, livro | modelo premium | raciocínio e escrita longa |
| Resumo local | modelo local (Windows) | privacidade e custo zero |
| Transcrição de imagem | modelo multimodal | requer visão |

**Controles:** cache por hash, lote, limite de tokens de saída, resumo hierárquico
(ramo → pessoa), e análise sob demanda em vez de varrer a árvore inteira.

---

## 10. Prioridade

**MVP (v1):**
- camada 0 e 1 completas (inventário + diagnóstico);
- botões "Detectar erros", "Detectar duplicatas", "Analisar esta pessoa";
- A-01, A-02, A-03, A-09, A-17;
- schema + cache + máscara de vivos.

**v1.1:**
- A-04, A-05, A-10, A-12, A-14, A-18;
- mapa de migração e linha do tempo;
- comparação entre exports.

**v1.2:**
- A-06, A-07 (hipóteses), A-19 (transcrição), A-13 (livro/PDF);
- chat com citações e "perguntas sugeridas".

**Depois:**
- colaboração local (compartilhar arquivo), sync opcional, marketplace de análises,
  integração com APIs (FamilySearch/MyHeritage) quando aprovadas.

---

## 11. Ideias de experiência ligadas à análise

- **Raio-X da árvore:** mapa de calor por geração/ramo mostrando onde falta dado.
- **Fila Jenga:** cartões "dente mole" no topo; cada resolução destrava outros.
- **Modo foco:** uma pessoa, uma pergunta, um próximo passo — sem dashboard.
- **Antes/depois:** comparar dois exports e ver o progresso da pesquisa.
- **Livro da família:** escolher ramo, gerar PDF com narrativa, mapas e fontes.
- **Mapa de migração:** arcos entre nascimento e óbito, filtrados por década.
- **Linha do tempo da família:** eventos sobrepostos (nascimentos, casamentos, mortes,
  eventos históricos).
- **"O que isso significa?"**: explicação leiga de cada termo e de cada conclusão.
- **Diário de pesquisa:** o que foi procurado, onde, quando, o que encontrou.
- **Modo entrevista:** roteiro para gravar parentes, com perguntas geradas pelas lacunas.

---

## 12. Perguntas abertas

1. O app analisa **uma árvore por vez** ou várias (materna/paterna) no mesmo espaço?
2. O usuário pode **editar** a árvore no app ou só visualizar/analisar e exportar?
3. Transcrição de documentos (A-19) entra no MVP ou é fase 2?
4. O "livro da família" é PDF, HTML ou ambos?
5. Qual o limite de pessoas para o modo gratuito (custo de IA)?
