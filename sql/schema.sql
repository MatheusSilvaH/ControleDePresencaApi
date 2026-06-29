-- =============================================================
-- Script de criação do banco de dados - Controle de Presença
-- PostgreSQL
-- =============================================================

-- -------------------------------------------------------------
-- Tabela: usuario
-- -------------------------------------------------------------
CREATE TABLE usuario (
    id          BIGSERIAL    PRIMARY KEY,
    nome        VARCHAR(255) NOT NULL,
    email       VARCHAR(255) NOT NULL UNIQUE,
    matricula   VARCHAR(50)  NOT NULL UNIQUE,
    senha       VARCHAR(255) NOT NULL,
    uid_nfc     VARCHAR(255) NULL,
    professor   BOOLEAN      NOT NULL DEFAULT FALSE
);

-- -------------------------------------------------------------
-- Tabela: leitor_presenca
-- -------------------------------------------------------------
CREATE TABLE leitor_presenca (
    id            BIGSERIAL    PRIMARY KEY,
    codigo_leitor VARCHAR(100) NOT NULL UNIQUE
);

-- -------------------------------------------------------------
-- Tabela: sala_aula
-- StatusSalaEnum: 1 = Aberta, 2 = Fechada
-- -------------------------------------------------------------
CREATE TABLE sala_aula (
    id                BIGSERIAL   PRIMARY KEY,
    id_usuario        BIGINT      NOT NULL,
    id_leitor         BIGINT      NOT NULL,
    data_criacao      TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    data_encerramento TIMESTAMPTZ NULL,
    status            SMALLINT    NOT NULL DEFAULT 1,
    CONSTRAINT fk_sala_usuario
        FOREIGN KEY (id_usuario) REFERENCES usuario (id)
        ON DELETE RESTRICT,
    CONSTRAINT fk_sala_leitor
        FOREIGN KEY (id_leitor) REFERENCES leitor_presenca (id)
        ON DELETE RESTRICT,
    CONSTRAINT ck_sala_status
        CHECK (status IN (1, 2))
);

-- -------------------------------------------------------------
-- Tabela: presenca
-- StatusPresencaEnum: 0 = Pendente, 1 = Valido, 2 = Invalido
-- -------------------------------------------------------------
CREATE TABLE presenca (
    id           BIGSERIAL   PRIMARY KEY,
    id_usuario   BIGINT      NOT NULL,
    id_sala      BIGINT      NOT NULL,
    data_criacao TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    status       SMALLINT    NOT NULL DEFAULT 0,
    CONSTRAINT fk_presenca_usuario
        FOREIGN KEY (id_usuario) REFERENCES usuario (id)
        ON DELETE RESTRICT,
    CONSTRAINT fk_presenca_sala
        FOREIGN KEY (id_sala) REFERENCES sala_aula (id)
        ON DELETE CASCADE,
    CONSTRAINT ck_presenca_status
        CHECK (status IN (0, 1, 2))
);

-- -------------------------------------------------------------
-- Índices auxiliares para os relacionamentos
-- -------------------------------------------------------------
CREATE INDEX idx_sala_id_usuario      ON sala_aula (id_usuario);
CREATE INDEX idx_sala_id_leitor       ON sala_aula (id_leitor);
CREATE INDEX idx_presenca_id_usuario  ON presenca (id_usuario);
CREATE INDEX idx_presenca_id_sala     ON presenca (id_sala);
