# Power BI report source and packaging status

The Power BI reports are maintained as text-based PBIP projects in the standalone project repositories. This monorepo is the shared orchestration and analytics workspace; its Power BI folders are not yet a complete mirror of all four standalone reports.

| Project | Canonical report repository | Current monorepo status |
|---|---|---|
| Climate Risk & Business Impact | [climate-risk-business-impact-analyzer](https://github.com/BrianSagini/climate-risk-business-impact-analyzer/tree/master/powerbi) | Full PBIP report and semantic model are present in the standalone repository; monorepo copy is incomplete. |
| Dark Store Intelligence | [dark-store-intelligence-dashboard](https://github.com/BrianSagini/dark-store-intelligence-dashboard/tree/master/powerbi) | Full PBIP report and semantic model are present in the standalone repository; monorepo copy is not currently tracked. |
| AI Hiring Bias Detector | [ai-hiring-bias-detector](https://github.com/BrianSagini/ai-hiring-bias-detector/tree/master/powerbi) | Report and semantic model structures are tracked in this monorepo and standalone repository. |
| Fraud Pattern Evolution | [fraud-pattern-evolution-tracker](https://github.com/BrianSagini/fraud-pattern-evolution-tracker/tree/master/powerbi) | Report and semantic model structures are tracked in this monorepo and standalone repository. |

## Reconciliation rule

Treat each standalone repository as the canonical source until a deliberate synchronization process is established. When copying a PBIP project into this monorepo:

1. Copy the complete report folder, semantic model folder, and root `.pbip` file together.
2. Preserve relative paths and all theme, report definition, visual, model, and TMDL files.
3. Compare the copied files against the source repository and record the source commit SHA.
4. Open the report in Power BI Desktop and verify the semantic model connection, page rendering, and visuals before describing it as verified.
5. Do not copy credentials, local caches, `.pbix` binaries, or machine-specific connection settings.

Historical Power BI verification described in `docs/how_i_built_this.md` refers to the original build environment and does not replace a fresh verification of the current files.
