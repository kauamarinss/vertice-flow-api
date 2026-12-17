-- Inicialização do PostgreSQL 16 para Vértice Flow
-- Papéis:
--   vertice_migrator : dono do schema, executa migrations (Alembic)
--   vertice_app      : runtime multi-tenant (LOGIN, NOBYPASSRLS)
--   vertice_platform : runtime da plataforma/admin (LOGIN, NOBYPASSRLS)
-- Nenhum papel da aplicação recebe BYPASSRLS; acesso cross-tenant da plataforma
-- virá de política RLS explícita (BE-02), compatível com Postgres gerenciado (Neon).

DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'vertice_migrator') THEN
        CREATE ROLE vertice_migrator
            LOGIN
            NOSUPERUSER
            NOCREATEDB
            NOCREATEROLE
            NOINHERIT
            NOREPLICATION
            NOBYPASSRLS
            PASSWORD 'vertice_migrator_dev';
    END IF;

    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'vertice_app') THEN
        CREATE ROLE vertice_app
            LOGIN
            NOSUPERUSER
            NOCREATEDB
            NOCREATEROLE
            NOINHERIT
            NOREPLICATION
            NOBYPASSRLS
            PASSWORD 'vertice_app_dev';
    END IF;

    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'vertice_platform') THEN
        CREATE ROLE vertice_platform
            LOGIN
            NOSUPERUSER
            NOCREATEDB
            NOCREATEROLE
            NOINHERIT
            NOREPLICATION
            NOBYPASSRLS
            PASSWORD 'vertice_platform_dev';
    END IF;
END
$$;

SELECT 'CREATE DATABASE vertice OWNER vertice_migrator'
WHERE NOT EXISTS (SELECT 1 FROM pg_database WHERE datname = 'vertice')\gexec

SELECT 'CREATE DATABASE vertice_test OWNER vertice_migrator'
WHERE NOT EXISTS (SELECT 1 FROM pg_database WHERE datname = 'vertice_test')\gexec

REVOKE ALL ON DATABASE vertice FROM PUBLIC;
REVOKE ALL ON DATABASE vertice_test FROM PUBLIC;

GRANT CONNECT ON DATABASE vertice TO vertice_migrator, vertice_app, vertice_platform;
GRANT CONNECT ON DATABASE vertice_test TO vertice_migrator, vertice_app, vertice_platform;

\connect vertice

REVOKE CREATE ON SCHEMA public FROM PUBLIC;
ALTER SCHEMA public OWNER TO vertice_migrator;
GRANT USAGE ON SCHEMA public TO vertice_app, vertice_platform;

ALTER DEFAULT PRIVILEGES FOR ROLE vertice_migrator IN SCHEMA public
    GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO vertice_app, vertice_platform;

ALTER DEFAULT PRIVILEGES FOR ROLE vertice_migrator IN SCHEMA public
    GRANT USAGE, SELECT ON SEQUENCES TO vertice_app, vertice_platform;

\connect vertice_test

REVOKE CREATE ON SCHEMA public FROM PUBLIC;
ALTER SCHEMA public OWNER TO vertice_migrator;
GRANT USAGE ON SCHEMA public TO vertice_app, vertice_platform;

ALTER DEFAULT PRIVILEGES FOR ROLE vertice_migrator IN SCHEMA public
    GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO vertice_app, vertice_platform;

ALTER DEFAULT PRIVILEGES FOR ROLE vertice_migrator IN SCHEMA public
    GRANT USAGE, SELECT ON SEQUENCES TO vertice_app, vertice_platform;
