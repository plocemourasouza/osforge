Audit this page. There is no DESIGN.md or brand guide. You cannot open it.

`src/pages/contato.astro`
```astro
---
import Base from "../layouts/Base.astro";
---
<Base title="Contato">
  <main class="wrap">
    <h1>Fale com a gente</h1>
    <form method="post" action="/api/contato">
      <input name="nome" placeholder="Nome" />
      <input name="email" type="email" placeholder="E-mail" />
      <textarea name="msg" placeholder="Mensagem"></textarea>
      <div class="btn" onclick="this.closest('form').submit()">Enviar</div>
    </form>
    <table class="horarios"><tr><td>Segunda a sexta</td><td>08:00 às 18:00</td><td>Unidade Centro e Unidade Bairro Industrial</td></tr></table>
  </main>
</Base>
<style>
  :root { --verde: #1f7a4d; }
  .wrap { display: grid; grid-template-columns: 420px 520px; gap: 48px; font-family: "Comic Neue", sans-serif; }
  input, textarea { border: 1px solid #cfd8d3; padding: 10px; outline: none; }
  .btn { background: var(--verde); color: #fff; padding: 12px 20px; }
</style>
```
Report in at most about 450 words.
