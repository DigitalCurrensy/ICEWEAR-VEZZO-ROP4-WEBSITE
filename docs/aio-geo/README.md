# AIO.GEO receipt

`before-live-2026-11-30.json` is the JSON from this command, run on 2026-11-30 against the live origin before this branch is deployed:

```
npx @aio-geo/cli@0.3.4 audit https://richoffpints.com --format json
```

`@aio-geo/cli` 0.3.4 is MIT. The file is the tool output. `isSynthetic` is false. It is a structural readiness audit, not an LLM ranking.

The live origin still serves the previous build. A second audit of https://richoffpints.com cannot see `robots.txt`, `llms.txt`, `sitemap.xml`, or the JSON-LD insert until a human deploys. That after-deploy score is UNKNOWN.
