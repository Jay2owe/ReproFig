# Changelog

## 0.5.3

Verify source tables and export them to pandas or CSV.

## 0.5.2 - 2026-12-10

- Replay figures whose declared inputs live beside the producer. Verify their
  checksums and count them against the reproduction input budget.
- Compare SVG drawings using their resolved clip and mark references so that
  generated IDs can change while differences in the visible drawing still fail.

- Detect source changes even when Windows reports identical file sizes and timestamps.

## 0.5.1 - 2026-08-26

- Add a one-call figure workflow with `data=`, path-valued `sources=`, automatic
  producer/version discovery, `reproduction=True` script capture, internal
  checksums, and automatic statistical-specification JSON fields.
- Render Plotly figures through `save_figure` without requiring a hashable
  figure object or manual record construction.
- Regenerate the diverse verification examples with minimal producer scripts
  and audited PNG and SVG source-code panels.

## 0.5.0 - 2026-08-26

- Add one shared readable naming policy for extracted evidence, public
  derivatives, companion tables, and separately reproduced figures.
- Add optional `export_name` overrides, deterministic collision suffixes, and
  a `legacy` naming mode for existing automation.
- Regenerate presentation and verification examples with readable unpacked
  evidence, reproduced carriers, reports, and rendered-code exports.

## 0.4.0 - 2026-08-26

- Separate statistical repeatability (`statistics_reproduced`), independent
  statistical verification (`statistics_independently_verified`), and complete
  saved-figure reproduction (`figure_reproduced`) while retaining legacy input
  aliases.
- Add an explicit trusted-producer runner with bounded temporary workspaces,
  portable audit reports, separately retained reproduced carriers, and passive
  data, statistics, display, and hash verification.
- Add Python and command-line reproduction interfaces without changing the
  ordinary save, inspect, extract, validate, or verify paths.
- Regenerate the general Matplotlib demonstration as a traceable baseline plus
  nine verification layers, including separately unpacked reproduced figures.

## 0.3.1 - 2026-08-26

- Deduplicate identical content-addressed table nodes when constructing proof
  graphs, so a figure can safely carry two named views of the same canonical
  comma-separated values table.
- Replace the application-specific PyFLASH verification demonstration with a
  synthetic Matplotlib example that begins with a plain user-entered table.

## 0.3.0 - 2026-08-25

- Add deterministic publication workbooks combining deduplicated source CSVs, figure indexes, complete statistical-test ledgers, exact probability values, sample sizes, confidence intervals, effect sizes, correction families, and declared analysis coverage.
- Add canonical evidence graphs, scientific claims, source-transformation reconstruction, sixteen independently recalculable statistical algorithms, semantic Matplotlib capture, and exact scientific-mark verification for SVG, PDF, and raster outputs.
- Add Ed25519 signatures, offline trust policies, signed verification attestations, password or X25519 recipient encryption for individual evidence sections, and safe public-derivative rules for protected evidence.
- Add scoped Python save interception, an atomic controlled-output broker, language-neutral R/Julia/JavaScript/MATLAB adapters, signed identity registries, and explicit recovery of stripped public figures.
- Preserve the dependency-free base workflow; add focused `[excel]` and complete `[proof]` optional installations.
- Integrate opt-in proof output and publication workbooks with PyFLASH, PyMicroglia, and the `plot-that` skill.

## 0.2.0 - 2026-08-25

- Add format-neutral save, embed, extract, inspect, validate, scan, publish, and bundle APIs.
- Add PDF, PNG, JPEG, TIFF, WebP, AVIF/HEIF, Office, HTML, HDF5, netCDF-4, FITS, and deterministic ZIP carriers.
- Add multi-record manifests, exact record hashes, safe public derivatives, and companion CSV regeneration.
- Add raster DPI presets, physical-size rendering, completed-file resolution checks, and explicit AVIF/HEIF re-encoding consent.
- Preserve the complete SVG API and legacy record compatibility.

## 0.1.0 - 2026-08-24

- Add the package-neutral `reprofig/1` schema and exact CSV serializers.
- Add atomic SVG embedding, extraction, validation, and legacy Dublin Core reading.
- Add one-way master, public, and minimal-public profiles with privacy checks.
- Add batch publication, cataloguing, captions, source checks, and command-line tools.
- Add Figure-Statistics Bundle and Research Object Crate interoperability.
