# Relatório — Uma Morte Gloriosa (47 págs.)
Arquivo: `js/data/suplementos/uma-morte-gloriosa.js` · gerador: `tools/sup_morte.py` · fonte exibida: “Uma Morte Gloriosa”.

## Incluído
| Conteúdo | Páginas | Itens |
|---|---|---|
| Ancestralidade **Jotun** (com benefícios próprios nos níveis 1, 2, 4, 5 e 8 no lugar da trilha de Novato) | 7–9 | 1 ancestralidade, 2 talentos, 5 níveis próprios, seções de lore (Sangue de Gigantes, A Wyrd, Criaturas de Tamanho 2…) |
| Profissões Jotun (tabela d20) | 9 | 20 profissões (categoria “Jotun”) |
| Religião **Deuses Sombrios** (Batalha, Destruição, Runas) | 6 | 1 religião |
| Equipamento inicial por riqueza (terras gélidas) | 6 | aba “Inicial” do equipamento |
| Trilhas | 10–12 | **Irrefreável** (Especialista); **Criomante, Escaldo, Espírito Guerreiro, Vidente** (Mestre) |
| Feitiços | 12–14 | 18 feitiços em Adivinhação, Água, Batalha, Espiritualismo (tradição nova), Maldição, Primal, Proibida e Runas |
| Relíquias | 22–23 | Brisingamen, Cinturão do Titã, Chifre Retumbante, Pedra do Fim, Nothung |

## Automatizado
- Jotun: Tamanho 2; níveis próprios no lugar da trilha de Novato; escolha de **um** benefício nos níveis 2, 4 e 8 (Magia ou o talento alternativo); Poder +1 e concessões de magia dos níveis que escolherem Magia.
- Irrefreável: Força +1 fixa e mais 1 atributo à escolha.
- Criomante (só Água) e Vidente (só Adivinhação) com restrição de tradição; níveis 10 como “só feitiço”.
- Treino com Armas do Jotun: dádiva automática (texto idêntico ao do livro básico).

## Dependências com outros livros
- **Espiritualismo**: o atributo (Vontade) foi confirmado na tabela de associações de *Saberes Ocultos*; os feitiços de graus 0, 1, 3 e 4 só existem lá — a etapa de Saberes completa a tradição. O validador mostra isso como aviso.
- **Fé Incerta** (gothi / Deuses Sombrios): o livro remete a esse suplemento; a religião foi incluída só com as tradições.

## Não incluído (justificado)
- Tabelas aleatórias (estatura, aparência, personalidade, antecedente, idade, “coisas interessantes”), textos de ambientação do Povo dos Ermos, ganchos de aventura e criaturas.

## Para você conferir
1. Nomes de feitiços reconstruídos de fonte decorativa (acentos e iniciais): Revelação Sangrenta, Jaula de Gelo, Lascas de Gelo, Golpe Impressionante, Encorajado pela Loucura, Ímpeto de Combate, Gargalhada dos Deuses Sombrios, Convocar os Einherjar, Chamar o Grande Corvo, Guerreiro Espiritual, Aceite Vosso Destino, Sede de Sangue, Conjurar Montaria Alada, Fonte de Eitr, Runa de Impacto, Runa de Penetração, Runa de Gelo, Runa de Vitalidade.
2. Jotun: Vida +6 em todos os níveis; nos níveis 2, 4 e 8 há escolha de um benefício; no nível 5, Ataque de Titã é fixo e a escolha é entre Magia e Proeza em Combate.

## Correções de infraestrutura feitas nesta etapa
- O extrator descartava linhas de texto a partir de 740 pt; corrigido (livro básico e Tumbas conferidos: sem diferença de conteúdo).
- Títulos em fonte decorativa agora são reconstruídos; travessões decorativos e subtítulos “trilha de mestre” removidos dos nomes.
- Novo padrão de confirmação para restrições (ver SUPLEMENTOS.md §5).
