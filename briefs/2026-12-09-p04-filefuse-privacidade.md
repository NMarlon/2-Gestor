# BRIEF — P-04 · Página de política de privacidade do FileFuse

**De:** GESTOR-P11 (a pedido do Marlon) · **Para:** OpenCode · **Data:** 2026-12-09
**Repo:** `C:\MarlonScripts\Site TechFinder Servicos`
**Escopo:** **criar** `FileFuse/privacidade/index.html` e **apontar** o link morto do rodapé
de `FileFuse/index.html`. Nada mais. **Sem deploy** (FTP só com autorização explícita).

## 0. O defeito que isto corrige

`FileFuse/index.html`, linha 436-437:

```html
<!-- PENDENTE: destino real da política de privacidade -->
<a href="#">Política de privacidade</a>
```

O link não leva a lugar nenhum. A página não existe em nenhuma língua.

## 1. URL canônica (decidida)

`https://techfinder.dev.br/FileFuse/privacidade/`

Diretório com `index.html`, igual a `/FileFuse/` e `/Pathway/`. Caminho no repo:
`FileFuse/privacidade/index.html`. Nada de `.html` na URL pública.

## 2. Regra de conteúdo — leia antes de escrever

**Só entra afirmação que o próprio site já publica.** O texto abaixo é o conteúdo final;
não acrescente cláusula, prazo, endereço, razão social, CNPJ, DPO ou servidor que não esteja
aqui. Se faltar algo, o lugar é a lista do §5, não a página.

Afirmações que sustentam o texto (todas já no site):
- `FileFuse/index.html` l.200: ferramentas "local e previsível";
- l.250: "Atualizações verificadas por Ed25519, telemetria opcional e nenhuma coleta de dados sensíveis";
- l.308: "Dados sensíveis ficam fora da coleta. O rastreamento é anônimo e a telemetria é opcional.";
- l.424: "O FileFuse coleta apenas telemetria anônima de interface (cliques e engajamento)…
  Nenhum código ou texto processado por você é enviado ou armazenado."
- Contato público do site: `faleconosco@techfinder.dev.br`.

## 3. Conteúdo da página

Estrutura visual: **copie** o `<head>`, o CSS e o padrão de header/footer de
`FileFuse/index.html`. Não invente classe, cor ou componente novo. Título e `meta
description` próprios.

Texto (copie literalmente, ajustando apenas a marcação HTML):

```markdown
# Política de privacidade — FileFuse

**Última atualização: 9 de dezembro de 2026.**

O FileFuse é um aplicativo da Tech Finder. Esta página explica, em linguagem direta, o que o
aplicativo faz com os seus dados — e o que ele não faz.

## O que o FileFuse processa

O FileFuse trabalha localmente. Os arquivos que você abre, o conteúdo que ele processa e o
resultado que ele gera ficam na sua máquina. O aplicativo não envia arquivos, texto, nomes de
arquivo ou qualquer conteúdo processado para nós ou para terceiros.

## O que o FileFuse não coleta

- Conteúdo de arquivos, imagens, texto ou qualquer material que você processe.
- Nomes de arquivos, caminhos ou pastas.
- Dados sensíveis, em qualquer categoria.

## Telemetria

O FileFuse coleta apenas telemetria anônima de interface — por exemplo, quais ferramentas
foram abertas e como o app é usado. Essa telemetria:

- é **opcional** — o aplicativo funciona normalmente sem ela;
- é **anônima** — não permite identificar você;
- **não** inclui o conteúdo processado, nem nomes de arquivos.

O objetivo é um só: saber quais partes do aplicativo merecem atenção e melhoria.

## Atualizações

As atualizações do FileFuse são verificadas por assinatura **Ed25519** antes de serem
aplicadas, para que o app recuse um pacote alterado por terceiros.

## O site

O site mede audiência **sem cookies** e sem publicidade:

- um script do próprio site registra a página vista, o tipo de evento, o dispositivo, o
  navegador, o sistema operacional e o país estimado;
- o endereço IP é convertido em um código (hash) e usado apenas para limitar o número de
  requisições por minuto — não é guardado em texto legível;
- o site respeita o sinal `DoNotTrack` do navegador e pode ser desativado em qualquer página
  com `?nometrics=1`;
- não há cookies de publicidade nem rastreadores de redes sociais.

O site é servido pela Cloudflare, que processa dados técnicos de conexão (endereço IP, agente
do navegador) para segurança e desempenho e injeta seu próprio beacon de análise
(Cloudflare Web Analytics).

## Seus direitos (LGPD)

Nos termos da Lei nº 13.709/2018 (LGPD), você pode solicitar informação sobre o tratamento
de dados, correção, anonimização ou eliminação de dados, e revogar consentimento. Como a
telemetria é anônima e o processamento é local, na prática não mantemos dados pessoais
vinculados a você — mas o pedido pode ser feito a qualquer momento.

## Contato

Dúvidas sobre esta política ou sobre dados:
[faleconosco@techfinder.dev.br](mailto:faleconosco@techfinder.dev.br)

## Alterações desta política

Se esta política mudar, a data de "última atualização" no topo muda junto. A versão em vigor
é sempre a que está nesta página.
```

## 4. Ajustes de integração

1. Em `FileFuse/index.html`, substituir o bloco da linha 436-437 por:

```html
<a href="/FileFuse/privacidade/">Política de privacidade</a>
```

(removendo o comentário `PENDENTE`).

2. Se existir `sitemap.xml` na raiz, acrescentar a URL nova. Se não existir, **não** crie.
3. Se `docs/ARQUITETURA-PAGINAS.md` tiver a lista de páginas, acrescente uma linha para a
   nova página. Se não tiver, não invente seção.
4. `lang="pt-BR"`, `canonical` e `og:` coerentes com o resto do site.

## 4.1 Decisões sobre as dúvidas do plano (aprovadas)

1. **Cloudflare:** a seção "O site" foi reescrita para dizer a verdade — há beacon do
   Cloudflare Web Analytics e há medição própria em `/api/collect.php`. **Não** afirmar
   "nenhum terceiro".
2. **Histórico público:** a frase sobre versão anterior foi **removida** (o repo não é
   público). Fica só a data de atualização.
3. **Nav:** os links de seção da página nova apontam para `/FileFuse/#...` (a página nova não
   tem âncoras próprias). Omitir `.spine`. Sem CSS novo.
4. **Identidade de commit:** `Marlon Rebello Viana <marlonrviana@gmail.com>`, branch `main`,
   conforme o repo. **Sem push.**
5. **`docs/METRICAS.md` diz "nada implementado" — está desatualizado** (o `metricas.js` está
   em produção). Não edite esse arquivo neste brief; o gestor registra a divergência.

## 5. O que NÃO entra (pendente de confirmação do Marlon — não invente)

Estes pontos foram deliberadamente deixados de fora porque eu não tenho o dado. Ficam no
relatório, não na página:

- razão social / CNPJ da entidade que assina;
- onde a telemetria é armazenada e por quanto tempo é retida;
- se a telemetria já está implementada hoje (o `docs/METRICAS.md` diz "plano para aprovação;
  nada implementado" — a página fala do produto, não do estado da implementação);
- e-mail dedicado a privacidade (hoje só existe `faleconosco@`).

## 6. Aceite

1. `FileFuse/privacidade/index.html` existe, abre sem erro de HTML e usa o CSS do site.
2. `grep -n 'privacidade' FileFuse/index.html` mostra o link novo e **zero** ocorrências de
   `PENDENTE: destino real`.
3. `grep -c 'faleconosco@techfinder.dev.br' FileFuse/privacidade/index.html` = 1.
4. Nenhuma outra página alterada. `git status --short` só com os arquivos do escopo.
5. Commit com autor próprio (`OPENCODE-P04 <p04@2gestor.local>` ou o que o repo usar),
   mensagem `P-04: politica de privacidade do FileFuse`. **Sem push, sem upload.**

## 7. Retorno

```
RESULTADO: ok | parcial | falhou
status: <1 linha>
arquivos_alterados: <lista>
comandos_executados: <os greps do aceite>
evidencia: <saída real>
nao_testado: <o que não rodou>
riscos: <o que pode estar errado>
proximo_passo: <1 linha>
```
