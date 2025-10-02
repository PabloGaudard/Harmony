INSERT INTO question_categories (id, name, `order`, active) VALUES
(7, 'Assédio Moral e Sexual', 1, true),
(8, 'Carga Excessiva de Trabalho', 2, true),
(9, 'Falta de Reconhecimento e Recompensa', 3, true),
(10, 'Ambiente de Trabalho Hostil', 4, true),
(11, 'Falta de Autonomia e Controle', 5, true),
(12, 'Pressão e Metas Irrealistas', 6, true),
(13, 'Insegurança de Empregabilidade', 7, true),
(14, 'Conflitos Interpessoais e Falta de Comunicação', 8, true),
(15, 'Desalinhamento Vida Profissional e Pessoal', 9, true);


-- Assédio Moral e Sexual (category_id = 7)
INSERT INTO questions (text, category_id) VALUES
("Nos últimos meses, fui alvo de humilhações ou comentários ofensivos no trabalho.", 7),
("Sinto-me intimidado(a) ou excluído(a) por colegas ou superiores.", 7),
("Presenciei ou vivenciei situações de assédio sexual no ambiente de trabalho.", 7),
("Recebi críticas excessivas ou injustas relacionadas ao meu desempenho.", 7),
("Meus colegas ou chefes espalham rumores ou fofocas sobre mim.", 7);

-- Carga Excessiva de Trabalho (category_id = 8)
INSERT INTO questions (text, category_id) VALUES
("Tenho mais tarefas do que consigo realizar em um dia normal de trabalho.", 8),
("Preciso trabalhar em ritmo acelerado constantemente para cumprir prazos.", 8),
("Frequentemente levo trabalho para casa ou faço horas extras não remuneradas.", 8),
("Sinto-me fisicamente exausto(a) ao final do dia de trabalho.", 8),
("Minhas demandas profissionais interferem na qualidade do meu trabalho.", 8);

-- Falta de Reconhecimento e Recompensa (category_id = 9)
INSERT INTO questions (text, category_id) VALUES
("Meus esforços no trabalho são valorizados pela liderança.", 9),
("Recebo feedback positivo quando desempenho bem minhas tarefas.", 9),
("Sinto que meu salário e benefícios são justos em relação ao meu trabalho.", 9),
("Minhas contribuições são ignoradas ou subestimadas.", 9),
("Não há incentivos ou recompensas para quem se dedica além do esperado.", 9);

-- Ambiente de Trabalho Hostil (category_id = 10)
INSERT INTO questions (text, category_id) VALUES
("O clima no meu local de trabalho é tenso ou desagradável.", 10),
("Sinto-me inseguro(a) para expressar minhas opiniões sem represálias.", 10),
("Há competição excessiva ou falta de cooperação entre colegas.", 10),
("Já presenciei gritos, xingamentos ou agressividade no ambiente de trabalho.", 10),
("Sinto que não posso confiar em meus colegas ou superiores.", 10);

-- Falta de Autonomia e Controle (category_id = 11)
INSERT INTO questions (text, category_id) VALUES
("Posso decidir como realizar minhas tarefas diárias.", 11),
("Tenho liberdade para organizar meu horário de trabalho conforme necessidade.", 11),
("Meu chefe microgerencia ou controla excessivamente meu trabalho.", 11),
("Não tenho voz ativa na definição de metas ou processos.", 11),
("Sinto que não tenho influência sobre decisões que afetam meu trabalho.", 11);

-- Pressão e Metas Irrealistas (category_id = 12)
INSERT INTO questions (text, category_id) VALUES
("As metas estabelecidas são impossíveis de cumprir com os recursos disponíveis.", 12),
("Sou pressionado(a) a atingir resultados sem suporte adequado.", 12),
("Meu desempenho é avaliado apenas por números, sem considerar contextos.", 12),
("Já fui penalizado(a) por não alcançar objetivos irreais.", 12),
("A cobrança por produtividade causa ansiedade constante.", 12);

-- Insegurança de Empregabilidade (category_id = 13)
INSERT INTO questions (text, category_id) VALUES
("Temo perder meu emprego nos próximos meses.", 13),
("A empresa já demitiu colegas sem justificativa clara.", 13),
("Sinto que meu cargo está em risco devido a reestruturações.", 13),
("Não recebo garantias sobre minha estabilidade na organização.", 13),
("A incerteza sobre meu futuro profissional me causa estresse.", 13);

-- Conflitos Interpessoais e Falta de Comunicação (category_id = 14)
INSERT INTO questions (text, category_id) VALUES
("Há falta de diálogo transparente entre líderes e equipe.", 14),
("Desentendimentos entre colegas afetam o ambiente de trabalho.", 14),
("Evito discutir problemas com superiores por medo de retaliação.", 14),
("As informações importantes não são compartilhadas adequadamente.", 14),
("Sinto que há 'panos quentes' em vez de soluções para conflitos.", 14);

-- Desalinhamento Vida Profissional e Pessoal (category_id = 15)
INSERT INTO questions (text, category_id) VALUES
("Meu trabalho me impede de dedicar tempo à família ou lazer.", 15),
("Checo e-mails ou mensagens de trabalho fora do horário regular.", 15),
("Meus horários de trabalho são imprevisíveis ou desequilibrados.", 15),
("Sinto culpa por não estar disponível o tempo todo para o trabalho.", 15),
("Minha saúde física/mental piorou devido à sobrecarga profissional.", 15);
