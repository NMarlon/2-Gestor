# P-04 · Publicação — HostGator + techfinder.dev.br

**Aberto:** 2026-11-30
**Mudança de alvo:** o brief v1 previa GitHub Pages. Não vale mais.

| Campo | Valor |
|---|---|
| Domínio | `techfinder.dev.br` (com `www`) |
| Registrador / hospedagem | HostGator |
| Estado do DNS | **não resolve** em 2026-11-30 23:01 — `nslookup` devolve o nome sem endereço, `curl` não conecta |
| Estado do site | pronto, `4-Portfolio` em `047be25`, 69 KB, sem remote |
| Autorizado publicar | **não** |

---

## 1. Decisão pendente: marca ou nome

O site diz **"Marlon Viana — Desenvolvedor Full Stack e Cientista de Dados"** em
título, hero, rodapé e Open Graph. A palavra "TechFinder" não aparece em nenhum
arquivo. O domínio é uma marca, não um nome.

Isso não é detalhe de rodapé: muda título, `og:site_name`, o texto do hero, o
rodapé e a assinatura dos cases. Três caminhos:

- **A. Domínio de marca, site pessoal** — `techfinder.dev.br` aponta para o site
  que continua dizendo "Marlon Viana". Precisa só de uma linha de contexto no
  rodapé ("TechFinder é o nome do meu estúdio"). Menor esforço, honesto.
- **B. Marca de verdade** — o site vira TechFinder, com Marlon como o
  desenvolvedor por trás. Muda copy inteira, é outro brief.
- **C. Domínio neutro** — funciona como está, sem menção à marca.

**Sem decisão, não publico.** Publicar o nome no domínio errado é o tipo de erro
que aparece no primeiro compartilhamento.

## 2. O que preciso do Marlon para publicar

Nada aqui é conteúdo: é acesso. Todos os valores vão para `.env`, nunca para o
chat, commit ou print. Eu confirmo presença e tamanho, jamais o valor.

1. **Tipo de plano** — hospedagem compartilhada comum, ou plano WordPress
   (hPanel)? Isso decide onde os arquivos entram e se existe um WordPress já
   instalado ocupando a raiz.
2. **`public_html` —** o site entra na raiz ou em subpasta? Se já houver
   `index.php` de WordPress na raiz, ele tem que sair ou o site entra em
   subdiretório com redirecionamento.
3. **Acesso de publicação** — em ordem de preferência:
   - **SSH** (chave ou senha): melhor caminho, permite `rsync`, diff e rollback.
   - **SFTP** (host, usuário, senha, porta): funciona, sem diff.
   - **Token da API do cPanel**: evita senha, mas é mais frágil.
4. **PHP e HTTPS** — versão do PHP ativa (só relevante se houver WordPress) e se
   o certificado Let's Encrypt já foi emitido para o domínio.

## 3. Método de publicação (proposto)

Site estático não precisa de WordPress nem de build:

1. Enviar `index.html`, `404.html`, `projetos/`, `assets/` para `public_html`
   (ou subpasta decidida).
2. `404.html` + `.htaccess` com `ErrorDocument 404 /404.html`. Confirmar que o
   `mod_rewrite` está ativo para servir URLs sem `.html`, se quisermos.
3. HTTPS forçado: redirect 301 de `http` e de `www` para o canônico escolhido —
   **um** canônico, não os dois.
4. Cache: `Cache-Control` longo em `assets/` (CSS, JS, WebP têm nome fixo; se
   mudarem, muda o nome do arquivo).
5. **Sem** WordPress, **sem** plugin, **sem** banco. Se a HostGator instalar WP
   por padrão, ele sai da raiz.

Rollback: guardar o conteúdo anterior de `public_html` antes de sobrescrever.
Primeira publicação é sempre para pasta de teste (`/beta/`) se o domínio já
estiver servindo algo.

## 4. Ordem de execução

1. Marlon responde §1 e §2.
2. Eu confirmo que o DNS resolve e que o `www` acompanha.
3. Teste local: `python -m http.server` + as oito rotas em `200` (já verificado).
4. Publicação em `/beta/` com `noindex`.
5. Revisão visual nos dois temas, no domínio real.
6. Só então promover para a raiz, com aprovação explícita.
