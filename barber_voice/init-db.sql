-- Garante que as extensões necessárias estejam instaladas (opcional, mas boa prática)
-- CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- 1. Tabela de Clientes
CREATE TABLE clientes (
    id_cliente SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    telefone VARCHAR(20) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE,
    data_cadastro TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 2. Tabela de Serviços
CREATE TABLE servicos (
    id_servico SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    duracao_minutos INTEGER NOT NULL,
    preco NUMERIC(10, 2) NOT NULL
);

-- Inserção de dados básicos (seed data)
INSERT INTO servicos (nome, duracao_minutos, preco) VALUES
('Corte Social', 45, 40.00),
('Barba Clássica', 30, 30.00),
('Combo (Corte + Barba)', 75, 65.00);

-- 3. Tabela de Agendamentos
CREATE TABLE agendamentos (
    id_agendamento SERIAL PRIMARY KEY,
    id_cliente INTEGER REFERENCES clientes(id_cliente) ON DELETE CASCADE,
    id_servico INTEGER REFERENCES servicos(id_servico) ON DELETE RESTRICT,
    -- Em um MVP, podemos deixar o id_profissional de fora por enquanto
    data_hora_inicio TIMESTAMP WITHOUT TIME ZONE NOT NULL,
    status VARCHAR(20) DEFAULT 'Agendado' CHECK (status IN ('Agendado', 'Cancelado', 'Concluído')),
    data_agendamento TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Criação de índice para otimizar consultas por horário
CREATE INDEX idx_agendamento_hora ON agendamentos (data_hora_inicio);