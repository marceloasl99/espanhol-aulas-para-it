# Aula 105 — Identidad y acceso: SSO, MFA y chau a las contraseñas compartidas

*Fase 3 · Módulo 11 — Cibersegurança Industrial, Identidade e Gestão de Crises*

## 📌 Resumo da regra

**Autenticar** é comprovar quem é; **autorizar** é decidir o que pode fazer. **SSO** dá um login para várias aplicações; **MFA** combina fatores de tipos diferentes. **SAML** (asserção em XML) e **OIDC** (token de identidade, sobre OAuth 2.0) deixam a aplicação confiar no provedor de identidade sem receber a senha. Conta compartilhada tira a rastreabilidade.

## 🇦🇷 vs. 🇪🇸 Tabela rápida

| | 🇦🇷 Argentina | 🇪🇸 Espanha |
| :--- | :--- | :--- |
| Senha (fala) | *clave*, *contraseña* | *contraseña* |
| Anotar | *anotar* | *apuntar*, *anotar* |
| Dar bronca | *retar* | *regañar*, *reñir* |
| Não escrevam | *no escriban* | *no escribáis* |

## 💬 5 frases de ouro

1. **Primero te autenticás y después se revisa qué podés hacer.** — Primeiro você se autentica e depois se verifica o que pode fazer.
2. **Dos claves no son dos factores.** — Duas senhas não são dois fatores.
3. **Con una cuenta compartida no sabemos quién hizo el cambio.** — Com uma conta compartilhada não sabemos quem fez a mudança.
4. **Cada operador se identifica con su tarjeta y un PIN.** — Cada operador se identifica com o crachá e um PIN.
5. **No vengo a retarte, quiero entender cómo trabajan.** — Não vim te dar bronca, quero entender como vocês trabalham.

## ⚠️ Alerta de portunhol

- ❌ *"cuenta compartillada"* → ✅ **cuenta compartida**: o verbo é *compartir*.
- ❌ *"la senha"* → ✅ **la clave** ou **la contraseña**.

## ✍️ Mini-treino

1. Complete: *Dos claves no son dos ______.*
2. Traduza: "Com uma conta compartilhada não sabemos quem fez a mudança."
3. Complete com o voseo de *entrar*: *Vos ______ una vez y usás varias aplicaciones.*

**Gabarito:** 1) factores · 2) Con una cuenta compartida no sabemos quién hizo el cambio. · 3) entrás
