# INNOVATION_FDH — Envio automático da Folha de Horas

Robot que envia automaticamente a Folha de Horas mensal (PDF) por email a todos os colaboradores da empresa, com mensagem bilingue (PT/FR).

## O que faz

1. Pede o mês e o ano (ex: `05` / `2026`)
2. Localiza o PDF da Folha de Horas na pasta configurada
3. Lê a lista de colaboradores do ficheiro `Base.txt`
4. Envia o mesmo PDF a cada colaborador via Gmail (SMTP SSL)

## Estrutura do Base.txt

Cada linha representa um colaborador, separado por ponto e vírgula:

```
Nome;email@exemplo.com;nome_do_recibo.pdf
```

> O campo `recibo` não é usado neste script — é partilhado com o robot `INNOVATION_BulletinSalaire`.

## Configuração

Antes de correr, ajustar no ficheiro `fdh.py`:

| Variável | Descrição |
|---|---|
| `caminho_fdh` | Caminho completo para o PDF da Folha de Horas |
| `arquivo_txt` | Caminho para o `Base.txt` com a lista de colaboradores |
| `remetente_email` | Endereço Gmail remetente |
| `senha_email` | Password de aplicação Gmail (ver abaixo) |

### Password de aplicação Gmail

Não usar a password normal da conta. Gerar uma **App Password** em:
`Conta Google → Segurança → Verificação em dois passos → Palavras-passe de aplicações`

## Como correr

```bash
python fdh.py
```

O programa pede o mês e o ano interativamente e envia os emails.

## Dependências

Apenas bibliotecas padrão do Python — não requer instalação adicional.

```
smtplib  (stdlib)
email    (stdlib)
os       (stdlib)
```

## Exemplo de email enviado

**Assunto:** `Folha de Horas 05-2026`

**Corpo:**
> Caro colaborador \ Cher collaborateur,
>
> Em anexo segue a sua folha de horas de 05-2026.
>
> Veuillez trouver ci-joint votre feuille d'heures de 05-2026.
