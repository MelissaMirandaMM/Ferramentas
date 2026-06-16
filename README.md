# Validação Computacional: Efeito de Ordem e Sistemas Emaranhados

Este repositório contém o conjunto de ferramentas de simulação desenvolvidas para validar a modelagem matemática apresentada no TCC sobre Cognição Quântica e Inteligência Artificial.

## 🛠 Tecnologias Utilizadas
Os experimentos foram estruturados em três frentes para garantir robustez e reprodutibilidade:

* Google Cirq: Utilizado para a simulação de estados e validação do emaranhamento (Estado de Bell).
* IBM Qiskit: Utilizado para a montagem de circuitos, testes de amostragem estatística e visualização topológica.
* NumPy: Utilizado para a demonstração algébrica da não-comutatividade e a prova do Efeito de Ordem através de matrizes 4x4.

## 📂 Estrutura do Repositório
* efeito_ordem.py: Script central que implementa os operadores de projeção e prova a quebra da comutatividade (Efeito de Ordem) através de álgebra linear.
* simulacao_cirq.py: Circuito quântico focado na geração e medição de estados emaranhados via Google Cirq.
* simulacao_ibm.py: Circuito quântico para validação estatística em ambiente Qiskit.

## 🚀 Como Executar
Certifique-se de ter o Python 3.x instalado e as dependências configuradas:

1. Instale os pacotes necessários:
   pip install qiskit qiskit-aer cirq numpy matplotlib

2. Execute o script de validação do Efeito de Ordem:
   python efeito_ordem.py

3. Execute as validações de emaranhamento:
   python simulacao_cirq.py
   python simulacao_ibm.py

## 📝 Notas Acadêmicas
Os resultados gerados por estes scripts (histogramas e saídas de terminal) formam a base empírica do Capítulo 3 do presente trabalho, demonstrando que sistemas quânticos emaranhados exibem uma sensibilidade contextual à ordem de medição que é inacessível a modelos bayesianos clássicos.
