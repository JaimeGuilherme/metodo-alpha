# Apuração Hotmart no CPF (Método Alpha)

Script local que lê o CSV de vendas exportado da Hotmart e gera, **por produto e por mês**:
Receita Bruta, Reembolsos, Taxas, Comissões e Lucro Líquido Real, com o IR separado em três partes:

1. **IR Carnê-Leão Mensal**: o DARF do mês, pela tabela progressiva com o redutor da Lei 15.270/2025.
2. **Reserva Adicional Ajuste Anual**: a diferença até a alíquota marginal, que você paga na Declaração de Ajuste Anual quando já tem outra renda tributável (ex.: salário) acima da faixa de isenção.
3. **Reserva Total de IR** = (1) + (2). É ela que entra no cálculo do Lucro Líquido Real.

Roda só no seu computador, com Python 3.9+ e nenhuma biblioteca extra. Nada é enviado para fora.

> É uma estimativa para **reservar caixa**. A apuração oficial é feita no carnê-leão web (e-CAC). Valide as regras abaixo com um contador antes de usar os números para pagar DARF.

## Arquivos

| Arquivo | Para quê |
|---|---|
| `apuracao_hotmart.py` | O script |
| `config_apuracao.json` | Tabela de IR, deduções, nomes de colunas e status (tudo editável) |
| `exemplo_vendas_hotmart_FICTICIO.csv` | CSV de teste com dados inventados (out e nov/2026) |
| `exemplo_saida/` | O que o script gera para o CSV de teste |

## Como usar

1. Na Hotmart: **Minhas vendas → Exportar** (CSV) para o período desejado. Salve, por exemplo, como `vendas_2026-11.csv`.
2. Coloque o CSV na mesma pasta do script (ou passe o caminho completo).
3. Rode:

```bash
python3 apuracao_hotmart.py vendas_2026-11.csv
python3 apuracao_hotmart.py vendas.csv --mes 2026-11                # só um mês
python3 apuracao_hotmart.py vendas.csv --saida relatorios/          # pasta de saída
python3 apuracao_hotmart.py vendas.csv --outros-rendimentos "1.500,00"  # outra renda no carnê-leão do mês
python3 apuracao_hotmart.py vendas.csv --aliquota-marginal 22,5         # muda a alíquota marginal do ajuste anual
python3 apuracao_hotmart.py vendas.csv --sem-ajuste-anual               # só o carnê-leão, sem reserva adicional
```

No Windows, use `py` no lugar de `python3`.

### O que sai

- Tabela no terminal, por mês e produto.
- `apuracao_produtos_<mes|completo>.csv`: uma linha por mês × produto.
- `apuracao_mensal_<mes|completo>.csv`: resumo do mês com o cálculo do carnê-leão passo a passo.
- `apuracao_<mes|completo>.md`: relatório legível.

Os CSVs saem com `;` e vírgula decimal, prontos para abrir no Excel/Google Planilhas em português.

## Regras de cálculo

| Métrica | Como é calculada |
|---|---|
| Receita Bruta | Soma do valor de todas as vendas pagas (aprovadas/completas **e** depois reembolsadas) |
| Reembolsos | Valor das vendas com status de reembolso ou chargeback |
| Taxas | Taxa Hotmart das vendas efetivas (supõe que a Hotmart estorna a taxa no reembolso) |
| Comissões | Comissão de afiliado/coprodutor das vendas efetivas (se a coluna existir) |
| Líquido recebido | Bruta − Reembolsos − Taxas − Comissões |
| (1) IR Carnê-Leão Mensal | IR do mês (ver abaixo), rateado entre os produtos pela base de cada um |
| (2) Reserva Adicional Ajuste Anual | máx(0; base × alíquota marginal − IR Carnê-Leão) |
| (3) Reserva Total de IR | (1) + (2) |
| Lucro Líquido Real | Líquido recebido − Reserva Total de IR |

### Imposto (carnê-leão, pessoa física)

Para cada mês:

1. **Rendimentos** = base Hotmart do mês + `outros_rendimentos_mensais`.
   - Base Hotmart padrão: `receita_menos_reembolsos` (conservador, não desconta taxas).
   - Alternativa no config: `liquido_recebido` (desconta taxas e comissões). **Confirme com contador** qual vale no seu caso.
2. **Deduções**: desconto simplificado mensal (R$ 607,20) **ou**, se `usar_desconto_simplificado` = false, a soma de `deducoes_mensais` (dependentes, INSS, pensão, livro-caixa).
3. **Base** = Rendimentos − Deduções → aplica a tabela progressiva mensal.
4. **Redutor da Lei 15.270/2025**, calculado sobre os rendimentos do mês:
   - até R$ 5.000,00: reduz até R$ 312,89 (na prática, zera o imposto);
   - de R$ 5.000,01 a R$ 7.350,00: redução = 978,62 − 0,133145 × rendimentos;
   - acima de R$ 7.350,00: sem redução.
5. IR a pagar = tabela − redutor (nunca negativo). DARF vence no último dia útil do mês seguinte.

`outros_rendimentos_mensais` é só para outra renda que **também** vai para o carnê-leão (ex.: aulas particulares recebidas de pessoa física). Salário com IR retido na fonte **não** entra aí: ele é tratado pela reserva do ajuste anual abaixo.

### Reserva Adicional do Ajuste Anual

O carnê-leão mensal olha só a renda Hotmart do mês, por isso ela pode sair isenta pelo redutor. Na Declaração de Ajuste Anual, porém, essa renda soma com o seu salário (ou outra renda tributável). Se essa outra renda já passa da faixa de isenção, cada real da Hotmart é tributado pela alíquota marginal. O script reserva essa diferença:

```
(2) = máx(0; base Hotmart do mês × aliquota_marginal_ajuste_anual − (1) IR Carnê-Leão do mês)
(3) = (1) + (2)   → na prática, a reserva total fica igual a base × alíquota marginal
```

Configuração em `config_apuracao.json → ajuste_anual`:

| Campo | Padrão | Para quê |
|---|---|---|
| `ativo` | `true` | `false` desliga a reserva adicional (reserva total = carnê-leão) |
| `aliquota_marginal_ajuste_anual` | `0.275` | sua alíquota marginal no ajuste (27,5% é a faixa máxima) |

A reserva (2) não é paga por DARF mensal: guarde o valor e use para quitar o saldo a pagar da declaração (ou as quotas). É conservadora: não considera o redutor anual da Lei 15.270/2025 nem deduções anuais (dependentes, saúde, educação, PGBL), que podem baixar o valor final.

Tabela progressiva mensal 2026 (no config, conferida em 14/12/2026):

| Base mensal | Alíquota | Parcela a deduzir |
|---|---:|---:|
| até 2.428,80 | 0% | 0,00 |
| 2.428,81 a 2.826,65 | 7,5% | 182,16 |
| 2.826,66 a 3.751,05 | 15% | 394,16 |
| 3.751,06 a 4.664,68 | 22,5% | 675,49 |
| acima de 4.664,68 | 27,5% | 908,73 |

Fontes: [Receita Federal orienta cálculo da redução do IR (Senior)](https://documentacao.senior.com.br/exigenciaslegais/noticias/federal/2025/2025-12-16-rf-orienta-fontes-pagadoras-e-contribuintes-a-calcular-reducao-do-imposto-de-renda-a-partir-de-1-de-janeiro-de-2026), [Tabela IRPF 2026 (contabilidade.com)](https://contabilidade.com/blog/tabela-irpf-2026-faixas-aliquotas-reducao-do-imposto-e-historico-atualizado/). Quando a tabela mudar (normalmente em janeiro), edite só o bloco `tabela_irpf_mensal` do config.

## Suposições (confira antes de usar com dados reais)

1. **Nomes das colunas do CSV da Hotmart.** Não tive acesso a uma exportação real; os nomes variam por versão e idioma. O script procura vários apelidos (ignorando maiúsculas e acentos), listados em `config_apuracao.json → csv → colunas`. Se faltar uma coluna obrigatória (produto, status, data, valor), o script para e mostra as colunas que encontrou: basta adicionar o nome certo na lista.
2. **Qual coluna é o "valor".** A ordem de preferência começa por "Valor de compra sem impostos" / "Preço Total". Se o seu relatório trouxer preço com juros de parcelamento, escolha a coluna do valor do produto.
3. **Status.** Contam como venda: aprovado/completo. Contam como reembolso: reembolsado/chargeback/estornado/protesto. Os demais (cancelado, aguardando pagamento, expirado, disputa…) são ignorados e listados no aviso final.
4. **Mês de competência.** Usa a data da coluna "data" (aprovação/transação). Um reembolso entra no mês da venda original, não no mês em que foi devolvido. O carnê-leão segue o regime de caixa (mês do recebimento); se a diferença importar, exporte pela data de liberação do saldo e aponte essa coluna no config.
5. **Taxa estornada no reembolso.** Taxas e comissões de vendas reembolsadas não são somadas.
6. **Moeda.** Vendas fora de BRL são somadas sem conversão, com aviso.
7. **Números.** Separador (`;` ou `,`) e decimal são detectados sozinhos. Se um valor sair errado, force `"decimal": "virgula"` ou `"ponto"` no config.
8. **Tributação.** Supõe vendas de pessoa física recebidas como rendimento sujeito ao carnê-leão, sem IR retido na fonte pela Hotmart. Se houver retenção, desconte do valor da DARF manualmente.

## Teste rápido

```bash
python3 apuracao_hotmart.py exemplo_vendas_hotmart_FICTICIO.csv --saida /tmp/teste
```

Resultado esperado com o CSV fictício (alíquota marginal 27,5%):

| Mês | Base Hotmart | (1) Carnê-Leão | (2) Ajuste Anual | (3) Reserva Total | Lucro Líquido Real |
|---|---:|---:|---:|---:|---:|
| 2026-10 | R$ 4.834,00 | R$ 0,00 (zerado pelo redutor) | R$ 1.329,35 | R$ 1.329,35 | R$ 2.440,45 |
| 2026-11 | R$ 8.039,00 | R$ 1.135,02 | R$ 1.075,71 | R$ 2.210,73 | R$ 4.520,93 |
