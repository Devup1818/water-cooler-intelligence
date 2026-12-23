# Water Cooler Tender Intelligence & Command Center

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Open-source government procurement intelligence, IS 1475:2001 rate benchmarking, and post-award execution dashboard built around India's GeM and state tender portals (UP, RJ, MH, MP, GJ, HR).

---

## Quick Start

### 1. View the Field Notes Command Center
```bash
# Open directly in your browser
open intel/monitoring_preview.html

# Or serve locally on http://127.0.0.1:8787
cd intel && python3 run.py dashboard
```

### 2. Multi-Portal Sync
```bash
# Sweeps GeM and state portals (UP, RJ, MH, MP, GJ, HR), audits PDFs & updates dashboard
./intel/auto_sync.sh
```

---

## Cloud Deployment (Git · Supabase · Vercel)

The project is pre-configured for deployment to Supabase and Vercel:

* **Git / GitHub:** [`.gitignore`](.gitignore) excludes heavy binary PDFs and local secrets.
* **Supabase Cloud Database:** PostgreSQL schema in [`supabase/schema.sql`](supabase/schema.sql) and sample seed dataset in [`supabase/seed.sql`](supabase/seed.sql) (776 bids, 23 awards, 8 competitors).
* **Vercel Hosting:** Pre-configured [`vercel.json`](vercel.json) with root routing to the dashboard.

See the step-by-step guide in [`DEPLOYMENT.md`](DEPLOYMENT.md).

---

## Documentation

For the architectural overview, competitor intelligence structure, technical guardrails, and automation runbooks, see [`AGENTS.md`](AGENTS.md).

---

## Dashboard Views

1. **`[TENDERS RADAR]`** — Live upcoming bids with urgency countdowns, departments, and direct GeM document links.
2. **`[FIRMS & TERRITORY RADAR]`** — Competitor tracking across major brands and regional dealers, territory mapping, and market benchmarks.
3. **`[RATE BENCHMARKS (1–2 YR)]`** — IS 1475:2001 rate standards matrix and interactive L1 & MSE +15% margin calculator.
4. **`[RITES & DISPATCH LIFECYCLE]`** — 9-milestone post-award delivery schedule tracking.

---

## Contributing

Contributions, bug reports, and portal adapters are welcome. Please see [`CONTRIBUTING.md`](CONTRIBUTING.md).

## License

Released under the [MIT License](LICENSE).
