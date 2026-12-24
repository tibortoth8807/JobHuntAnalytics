# Power BI

1. Run `python -m jobhunt.export`. It writes four CSV files to `powerbi/data`.
2. In Power BI Desktop: *Get data > Text/CSV*, load all four.
3. Relationships, each one-to-many from the dimension to `fact_application`:
   `role_key`, `source_key`, `status_key`.
4. Add the measures from `measures.dax`.

Pages to build: **Funnel** (applications, invitations, talks, round 2), **Roles**, **Sources**, **Where it stops**.
