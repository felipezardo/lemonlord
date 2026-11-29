# Relatório — A Fome no Vazio (79 págs.)
Arquivo: `js/data/suplementos/a-fome-no-vazio.js` · gerador: `tools/sup_fome.py` · fonte exibida: “A Fome no Vazio”.

## Incluído
| Conteúdo | Páginas | Itens |
|---|---|---|
| Ancestralidades de homens-fera | 44–49 | **Fomoriano**, **Papão**, **Warg** (atributos por dados, Percepção/Vida por fórmula, Insanidade e Corrupção 1d3, nível 4) |
| Ancestralidade **Encarnação** (níveis próprios no lugar da trilha de Novato) | 73–76 | atributos, talentos, níveis 1, 2, 4, 5 e 8 (forma natural) e seções de regra (Forma Encarnada, Primeira Forma etc.) |
| Trilha **Sacerdote do Lorde Demônio** | 38–39 | níveis 1 e 2 (Novato), 5 (Especialista) e 8 (Mestre), com concessão de magia ligada ao culto |
| Religiões (cultos do Lorde Demônio) | 38 | 8 cultos com as 3 tradições associadas cada (tabela conferida palavra a palavra) |
| Feitiços da “Magia Demoníaca” | 39–42 | novos feitiços em Alquimia, Alteração, Batalha, Celestial, Demonologia, Destruição, Encantamento, Feérica, Fogo, Maldição, Necromancia, Proibida, Proteção, Sombras, Telepatia, Teletransporte e Transformação |
| Objetos dos cultos | 25–38 | Apocalipticon, Retentor do Juramento, O Espigão Seminal, Estandarte da Descrença, Instrumento das Revelações, Elmo de Caveira, O Grande Planetário, Néctar da Donzela da Noite |

## Automatizado
- Homens-fera: valores iniciais rolados ao escolher (botão para rolar de novo), Percepção = Intelecto + 2, Vida = Força + N, Insanidade/Corrupção rolados.
- Encarnação: Vida = Vontade, Força 0, Tamanho 1/4, Velocidade 2, aumento fixo de Intelecto e Vontade, escolha de um benefício nos níveis 2, 4, 5 e 8.
- Sacerdote do Lorde Demônio: tradição do culto e escolhas (duas tradições / uma tradição e um feitiço / dois feitiços) viram vagas ligadas à religião; escolher o culto na janela de Magia filtra as tradições.

## Dependências
- Os cultos e feitiços citam **Alquimia, Demonologia, Telepatia** (Expansão do Lorde Demônio, †) e **Feérica** (Beleza Terrível, ‡). Elas só poderão ser descobertas quando o suplemento que as define for carregado (o validador mostra avisos, não erros). *Saberes Ocultos* também lista essas tradições: a etapa dele deve completá-las.

## Não incluído (justificado)
- Criaturas, descrição do Vazio e das terras, regras de possessão e demais capítulos do Mestre; tabelas aleatórias (Doutrinação, Manifestação, Personalidade); introdução “Magia Demoníaca” e “Lutando pelo Lorde Demônio” (a segunda é usada como descrição da trilha).

## Limites conhecidos
- **Encarnação**: a **forma encarnada** (fusão com as estatísticas do hospedeiro) não é calculada. A ficha mostra a forma natural; o livro sugere uma segunda ficha para o hospedeiro e o bônus de Vida da forma encarnada (+4 por nível) deve ser lançado em Ajustes. O texto das regras está nos detalhes da ancestralidade.
- Feitiços de tradições ainda não definidas (Demonologia etc.) ficam guardados, mas só aparecem na lista quando a tradição existir.
