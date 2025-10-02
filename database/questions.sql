-- Pilar 1: Clareza
INSERT INTO questions (text, symptom, explanation, category_id) VALUES
('Sinto que minhas metas e prazos são realistas e atingíveis.', 'Estresse', 'Demandas inalcançáveis ativam o eixo HPA (hipotálamo-hipófise-adrenal), aumentando a liberação de cortisol e prejudicando funções cognitivas.', 1),
('Tenho clareza sobre minhas responsabilidades e o que esperam de mim.', 'Ansiedade', 'A falta de previsibilidade ativa a amígdala, aumentando a percepção de ameaça e gerando hiperatividade emocional.', 1),
('Meu trabalho é bem planejado, e consigo concluir minhas tarefas dentro do horário laboral.', 'Estresse', 'Sobrecarga constante leva à fadiga do córtex pré-frontal, reduzindo a capacidade de regulação emocional.', 1),
('Os objetivos estratégicos da empresa são claros e bem comunicados.', 'Ansiedade', 'A incerteza organizacional aumenta a ativação da amígdala, comprometendo a sensação de segurança.', 1),
('Sinto que recebo informações adequadas para realizar meu trabalho de forma eficiente.', 'Estresse', 'A falta de comunicação gera frustração e ativa o sistema de ameaça cerebral.', 1);

-- Pilar 2: Autonomia
INSERT INTO questions (text, symptom, explanation, category_id) VALUES
('Tenho liberdade para organizar minha rotina e priorizar minhas tarefas.', 'Ansiedade', 'A autonomia reduz a ativação da resposta ao estresse, aumentando a sensação de controle e bem-estar.', 2),
('Sinto que tenho autonomia para tomar decisões sobre meu trabalho.', 'Depressão', 'A ausência de controle reduz a liberação de dopamina e pode impactar negativamente a motivação e o engajamento.', 2),
('Meu desempenho e dedicação são reconhecidos de forma justa.', 'Depressão', 'A falta de reconhecimento reduz a ativação do circuito de recompensa, diminuindo a produção de serotonina e dopamina.', 2),
('Tenho oportunidades para dar sugestões e contribuir com melhorias.', 'Estresse', 'A ausência de participação ativa reduz o senso de pertencimento e engajamento.', 2),
('Sinto que minha opinião é levada em consideração na tomada de decisões.', 'Ansiedade', 'A falta de voz gera sensação de impotência e ativa respostas ao estresse.', 2);

-- Pilar 3: Equilíbrio
INSERT INTO questions (text, symptom, explanation, category_id) VALUES
('O trabalho exige esforço mental intenso e prolongado.', 'Estresse', 'Sobrecarga cognitiva aumenta a produção de cortisol, afetando a memória e a regulação emocional.', 3),
('Consigo manter um equilíbrio saudável entre minha vida pessoal e profissional.', 'Depressão', 'Desequilíbrio prolongado leva a esgotamento, baixa motivação e sintomas depressivos.', 3),
('Minha liderança se preocupa genuinamente com meu bem-estar.', 'Ansiedade', 'Relações interpessoais seguras reduzem a ativação da amígdala e aumentam a oxitocina, promovendo sensação de segurança.', 3),
('Tenho flexibilidade para lidar com necessidades pessoais sem impacto negativo.', 'Estresse', 'A rigidez excessiva gera sobrecarga emocional e impacto na produtividade.', 3),
('Me sinto descansado e recuperado após os períodos de descanso e férias.', 'Depressão', 'A ausência de recuperação adequada impacta os níveis de serotonina e dopamina, aumentando o risco de exaustão mental.', 3),
('Nos últimos 15 dias, tive dificuldade para controlar preocupações com meu desempenho no trabalho.', 'Ansiedade', 'Ativação da amígdala e córtex pré-frontal medial.', 3),
('Senti-me tão agitado(a) que não conseguia ficar parado(a) durante o trabalho.', 'Ansiedade', 'Excesso de noradrenalina no locus coeruleus.', 3);

-- Pilar 4: Relações
INSERT INTO questions (text, symptom, explanation, category_id) VALUES
('Sinto que posso contar com minha equipe quando preciso de ajuda.', 'Estresse', 'Relações de suporte social reduzem a ativação do eixo HPA, controlando a liberação de cortisol.', 4),
('Existe um ambiente de respeito e colaboração entre os times, líderes e áreas da empresa.', 'Ansiedade', 'Ambientes inseguros elevam os níveis de noradrenalina, impactando negativamente a regulação emocional.', 4),
('Me sinto seguro(a) para ser autêntico(a) no ambiente de trabalho, sem medo de julgamento.', 'Ansiedade', 'A autenticidade reduz a ativação do sistema de ameaça e aumenta a sensação de pertencimento.', 4),
('Minha equipe promove um ambiente seguro para troca de feedbacks.', 'Estresse', 'A ausência de segurança psicológica impacta a confiança e a inovação.', 4),
('Existe justiça e transparência nas decisões organizacionais.', 'Depressão', 'A percepção de injustiça ativa o córtex insular, relacionado à aversão e ao sofrimento emocional.', 4),
('Nos últimos dias, perdi o interesse em interagir com colegas de trabalho.', 'Depressão', 'Redução de dopamina no núcleo accumbens.', 4),
('Senti que minha equipe seria melhor sem mim.', 'Depressão', 'Hipoatividade do córtex pré-frontal dorsolateral.', 4),
('Nos últimos 12 meses, você foi alvo de humilhações, gritos ou comentários depreciativos por parte de colegas, superiores ou subordinados', 'Ansiedade', 'Ativa a amígdala (medo) e córtex insular (aversão), elevando cortisol e reduzindo serotonina.', 4);

-- Pilar 5: Crescimento
INSERT INTO questions (text, symptom, explanation, category_id) VALUES
('Meu trabalho proporciona aprendizado contínuo e desenvolvimento profissional.', 'Depressão', 'O aprendizado contínuo mantém a plasticidade cerebral e evita estagnação emocional.', 5),
('Sinto que tenho oportunidades justas de crescimento dentro da empresa.', 'Ansiedade', 'A percepção de estagnação ativa a resposta ao estresse e pode gerar sentimentos de impotência.', 5),
('A empresa incentiva meu desenvolvimento e investe na minha capacitação.', 'Estresse', 'A falta de incentivo reduz a motivação e pode aumentar a sensação de frustração e esgotamento.', 5),
('Tenho acesso a treinamentos e capacitações relevantes para minha função.', 'Depressão', 'A ausência de crescimento impacta a autoestima e o senso de progresso.', 5),
('Minha liderança apoia meu desenvolvimento profissional.', 'Ansiedade', 'A falta de suporte reduz a sensação de segurança e pode gerar desmotivação.', 5),
('Pensei que não valia a pena tentar melhorar minha posição na empresa.', 'Depressão', 'Redução de serotonina no giro do cíngulo.', 5),
('Considerei seriamente deixar o emprego por sentir que não tenho futuro aqui.', 'Depressão', 'Ativação do córtex orbitofrontal medial.', 5);
