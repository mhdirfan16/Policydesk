# ADR 8: Shared database with tenant isolation (RLS next)
Status: accepted

## Context
PolicyDesk serves multiple organisations (such as `acme` and `globex`) with a four-person team and a small v1 budget. A single SQLite file or small PostgreSQL cluster is cheap to run, while separate databases per customer multiply migrations, backups, and connection pools. The strongest argument for one database per customer is blast-radius protection: a missing `WHERE` clause cannot leak another organisation's policies.

## Options
- **One database per customer:** Physical isolation and trivial per-tenant delete/backup, but N× schema migrations, connection pools, and backup schedules.
- **Shared database with application + database locks (chosen):** One schema keyed by `tenant_id`, enforced in `app/repo.py` and backed by PostgreSQL Row Level Security (`db/postgres/schema_rls.sql`) when moving off SQLite.
- **Separate schema per customer in PostgreSQL:** Fewer servers than DB-per-tenant, but still requires N× migrations and dynamic search-path management.

## Decision
Use one shared database where every business table and query filters by `tenant_id`, cache keys include `tenant_id`, and automated cross-tenant tests block regressions. When migrating to PostgreSQL, enable `FORCE ROW LEVEL SECURITY` (`db/postgres/schema_rls.sql`) so the database enforces `tenant_id` even if an application query misses a filter.

## Consequences
Migrations, backups, and monitoring run once for all tenants, keeping ops simple and low-cost. A bug in a single SQL query could risk a leak while still on SQLite, so repository tests and RLS at Postgres scale are mandatory. All tenants share storage and noisy-neighbor limits until separated.

## Revisit when
An enterprise contract or data-residency rule requires a dedicated database or region, one tenant's load degrades others, or per-tenant restore SLAs diverge.
