# Revisão: TCC Revisado.docx × projeto RotaFormiga

Data: 02/12/2026. Todos os números do texto foram recalculados a partir dos arquivos em `resultados/`, e a bateria `testes.py` foi executada (13/13 aprovados).

---

## 1. O que já bate (conferido)

| Item do TCC | Situação |
|---|---|
| Malha: 1.583 vértices, 3.980 arcos, 46,0% mão única, grau 3,67 | ✅ igual ao `info.json` |
| Parâmetros da malha sintética (110 m, avenidas a cada 6 vias a 60 km/h, 30/40 km/h, 20% mão dupla, 7% removidos) | ✅ igual ao `grafo.py` |
| Algoritmo 3 (busca A*/Dijkstra) e heurística Haversine/vmax | ✅ igual ao `caminho_minimo.py` |
| Matriz por n Dijkstras de origem única com parada antecipada | ✅ |
| Algoritmo 4 (ACO), τ₀ = 1/(n·C_nn), elitismo, limites MAX-MIN, parâmetros padrão | ✅ |
| Reaproveitamento de feromônio com γ = 0,3 | ✅ |
| AG: torneio 3, OX 90%, inversão, elitismo 2, orçamento ≈ 4.000 rotas | ✅ (ver ressalva sobre a mutação no item 2.8) |
| Fatores de trânsito 1,8 / 3 / 5 / 10 e média de 153 vias afetadas | ✅ |
| Tabela 4 inteira (tempos, nós, 50,8% / 17,4%, 65,8%, 69,5%, mediana 72,3%, 18,0–96,4%, r = −0,68, 1,7×) | ✅ |
| Tabela 5 inteira (custos, gaps, acertos, tempos) | ✅ |
| Tabela 6 inteira, 8,8%, 2,9 min, máximo de 26,1%, 26 de 30 cenários, 33,4 → 25,5 iterações (−24%) | ✅ |
| Figura 11(b): 15,9% / 8,0% e 4,0% / 2,7% | ✅ (ver item 2.10) |
| 19 de 21 linhas recalculadas; 41 ms × 45 ms; ~0,25 s por reotimização | ✅ |
| Tabela 7 (sensibilidade) | ✅ (dois arredondamentos no item 2.13) |
| Força bruta 0,5 s com 9 paradas e cerca de 21 dias com 15 | ✅ |
| Python 3.13 nos experimentos | ✅ (`info.json`: 3.13.18) |

---

## 2. Divergências entre texto e projeto

### 🔴 Alta prioridade (a banca pode apontar)

**2.1 "Destino distinto / trajeto aberto" não existia no sistema → CORRIGIDO NO CÓDIGO**
O texto cita a escolha de partida, paradas e destino, além de rotas abertas, no Resumo, no Abstract, na Seção 3 (fluxo ii), na 3.3.1 (Planejamento e Subproblema), na 3.4 e nas Conclusões. O app só fazia rota fechada, e o depósito era sorteado. Agora a barra lateral tem duas novas opções:
- **Ponto de partida (depósito)**: Automático ou Escolher no mapa;
- **Destino final**: Retornar à partida (rota fechada) ou Escolher no mapa (rota aberta).

O suporte vale para ACO, AG, Held-Karp, força bruta, benchmark e trânsito dinâmico. Foi criado o teste `t_rota_aberta` em `testes.py`. Os resultados do TCC continuam valendo, porque a rota fechada não mudou e o Held-Karp reproduz os mesmos ótimos da Tabela 5.
➡️ **No texto:** a Figura 7 é um print antigo e não mostra as novas opções. Vale trocar o print e citar as opções na Seção 3.4. Também vale avisar que **os experimentos da Seção 3.5 usam rotas fechadas**.

**2.2 "Nos quatro restantes, o acidente não atingiu nenhum caminho" (Seção 3.5.3) é falso**
Nos 4 cenários sem redução (execuções 0, 9, 14 e 25), o acidente **atingiu** a rota: o trecho restante subiu de 26,8 → 34,2 min, 24,4 → 35,4, 22,7 → 33,3 e 23,5 → 28,1 min. O sistema apenas não encontrou alternativa melhor. Recalcular os caminhos deu o mesmo custo (não havia desvio mais rápido), e o ACO encontrou ordens iguais ou piores que a original.
➡️ Sugestão de texto: *"nos quatro restantes, o acidente atingiu a rota, mas não havia desvio nem reordenação mais vantajosos; nesses casos o sistema manteve a rota original, que continuou sendo a melhor opção."*

**2.3 O cenário dinâmico não usa A\* para recalcular os caminhos**
O texto atribui ao A\* o recálculo dos caminhos no dinâmico em 5 lugares: Seção 3.5.1 ("o A\* é utilizado para recalcular os caminhos..."), Tabela 6 ("caminhos recalculados (A\*)"), 3.5.3, 3.5.5 e Conclusões ("recálculo seletivo de caminhos via A\*"), além do rótulo da Figura 11(a). No código, `dinamico.py` chama `matriz_custos`, que usa **Dijkstra de origem única** (`dijkstra_um_para_todos`). Os custos são os mesmos (os dois algoritmos são exatos), então nenhum número muda, mas a afirmação está errada.
➡️ Opção A (recomendada, sem rodar nada de novo): trocar no texto por *"caminho mínimo (Dijkstra de origem única)"*. Na 3.5.1, a frase de validação pode virar: *"o A\* é o algoritmo das consultas ponto a ponto; sua admissibilidade garante que ele e o Dijkstra produzam os mesmos custos usados na matriz D"*. Já tirei o "(A\*)" do rótulo na tela do app.
➡️ Opção B: mudar o código para recalcular os pares afetados com A\*. Nesse caso seria preciso rodar de novo o E4 e atualizar os tempos de 41/45 ms.

### 🟠 Média prioridade (números ou afirmações inconsistentes)

**2.4 "O AG é de 8 a 14 vezes mais rápido" (3.5.2)**: pela Tabela 5, a razão vai de **2,2× (5 paradas) a 14,4× (50 paradas)**. Trocar por "de 2 a 14 vezes".

**2.5 "Desvio-padrão de 3 a 5 vezes menor" (3.5.2 e Conclusões)**: de 10 a 50 paradas a razão AG/ACO é 3,9× · 26,2× · 9,4× · 4,4× · 5,4×. Trocar por "de 4 a 26 vezes menor" ou "pelo menos 4 vezes menor".

**2.6 A Tabela 2 contradiz a Seção 3.5.2.** A Tabela 2 diz "15 pontos → alguns minutos" e "20 → vários anos". Pela taxa medida no próprio experimento (≈ 1,4 µs por permutação: 9! em 0,505 s), 15 pontos ((n−1)!/2 ≈ 43,6 bi) levariam **≈ 17 horas**, e 20 pontos **≈ 2.700 anos**. Além disso:
- a 3.5.2 fala em "15 **paradas**" (15! permutações, ≈ 21 dias), enquanto a Tabela 2 fala em "15 **pontos**";
- a tabela usa (n−1)!/2, que vale para o caso simétrico, mas o problema do sistema é **assimétrico** ((n−1)! rotas, o dobro).

➡️ Alinhar as estimativas da Tabela 2 às medições e acrescentar uma nota sobre a assimetria.

**2.7 "O ACO se torna o mais vantajoso a partir de 9 paradas" (3.5.2)**: isso vale só contra a força bruta. Pelo `e2b_escalabilidade.csv`, o **Held-Karp é mais rápido que o ACO até 13 paradas** (0,13 s contra 0,44 s com 13). O mesmo vale para a Conclusão, que fala em "inviabilidade prática dos métodos exatos acima de 13 paradas": 13 foi só o limite testado, não um limite demonstrado. A 3.3.3 diz ainda que "força bruta e Held-Karp são viáveis até 13 paradas", mas a força bruta só foi executada até 9.
➡️ Sugestão: *"a força bruta torna-se impraticável já a partir de 10 paradas; o Held-Karp permanece rápido até 13 paradas, mas seu tempo e sua memória (2ⁿ·n estados) crescem exponencialmente, o que o restringe a instâncias pequenas"*.

**2.8 A taxa de mutação do AG não é de 5%.** No `ag.py` (linha 44), a probabilidade de mutação é `pm × n/5`, ou seja, **20% com 20 paradas e 50% com 50 paradas**. Isso contradiz a própria Seção 2.4.1 ("entre 1% e 5%; valores altos transformam o AG em busca aleatória") e pode explicar parte da piora do AG com 30 e 50 paradas.
➡️ Ou se descreve isso no texto ("taxa base de 5%, escalada proporcionalmente ao número de paradas"), ou se fixa a taxa e se roda de novo o E2 (ver melhoria 3.2).

### 🟡 Baixa prioridade (ajustes finos)

**2.9 "A área principal é organizada em três abas" (3.4)**: o app tem **quatro**. A quarta é "Experimentos e validação", com benchmark, resultados do TCC e a bateria de 13 testes automáticos. Os testes (`testes.py`) não aparecem no texto; vale um parágrafo na 3.1.2 ou na 3.4, porque é uma evidência forte de validação.

**2.10 Figura 11(b)**: as duas curvas são normalizadas pelo custo final da colônia **reiniciada** (`graficos.py`, `hC / hB[:, -1:]`), e não cada uma pelo próprio custo final. Os valores 8,0% e 2,7% estão certos sob essa referência; cada uma pela própria daria 7,8% e 2,5%. Basta deixar claro no texto ou na legenda: "excesso sobre o custo final da colônia reiniciada".

**2.11 Faixas de distância (3.5.1)**: "redução de 76,7% (58,9 contra 280,0 nós)" mistura duas medidas. 76,7% é a média das reduções par a par, enquanto 58,9/280,0 dá 79,0%. O mesmo acontece em 73,4% (razão das médias: 74,2%) e em 58,3% (razão: 56,8%). Basta escrever "redução média par a par de 76,7%".

**2.12 Equação (6) do AG**: "aptidão ... acrescida de penalidades por descumprimento de restrições". A implementação não tem restrições nem penalidades: a aptidão é o próprio custo da rota (minimização). Vale uma frase na 3.3.2.

**2.13 Arredondamentos na Tabela 7**: β = 5, desvio-padrão **0,01** (0,0147, não 0,02); ρ = 0,1, custo **32,34** (32,3446, não 32,35).

**2.14 E-mails dos autores**: `...@gmail.com.br` (Murilo e Nycolas) e `...@hotmail.com.br` (Matheus) parecem erro de digitação, pois o Gmail não usa o domínio .com.br. Confirmar.

**2.15 Título × experimentos**: o título diz "em grafos **reais**" e o resumo fala em "malha urbana georreferenciada de Jundiaí", mas todos os experimentos rodaram na **malha sintética** (`info.json`). A 3.1.1 explica isso, mas a banca pode questionar. Ver melhoria 3.1.

---

## 3. Melhorias sugeridas no projeto

1. **Rodar os experimentos também na malha real do OpenStreetMap.** O cache em `cache/` carrega offline: 3.871 interseções, 7.892 arcos, 43,3% de mão única. Pelo menos o E1 (Dijkstra × A\*) e o E2 (ACO × AG) em malha real reforçariam o título. Atenção: hoje o `experimentos.py` grava sempre em `resultados/` e sobrescreveria os dados atuais. Seria preciso gravar em outra pasta (ex.: `resultados_osm/`).
2. **AG com mutação fixa** (ou fazer as duas versões), para que a comparação ACO × AG não dependa da escala da mutação (item 2.8).
3. **Partir a reotimização dinâmica da rota atual**: inserir a ordem planejada como solução inicial (elitista) do ACO. Isso garante que o ACO nunca fique pior que "manter a ordem", o que hoje acontece nos 4 cenários do item 2.2 (ex.: 35,2 contra 34,2 min). Muda os números da Tabela 6, então exige rodar o E4 de novo.
4. **Um experimento com rota aberta** (partida ≠ destino), já que agora o sistema permite. Ou deixar explícito no texto que a avaliação usou só rotas fechadas.
5. **Trocar os prints das Figuras 7 e 8** pela interface atual, que mostra a escolha de partida e destino.
