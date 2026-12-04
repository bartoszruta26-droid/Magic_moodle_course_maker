# Bounded YAML candidate — compatibility and safety

Previous experiments confirmed up to 8.08x faster SafeLoader→CSafeLoader and 18.11% lower peak RSS on 10,000 synthetic items (run 47406094857). Those measurements did not include policy preflight.

The new bounded_yaml module is experimental and not used by the production loader. It only uses safe loaders, imposes 2 MiB input, 64 collection levels and 200,000 parser events, rejects aliases (including recursive and exponential alias expansion) and non-mapping documents. This is intentionally more restrictive than safe_load and must not silently replace it. Auto uses the native safe loader if available; forced C fails explicitly if unavailable. Compare complete course load on real tracked inputs and synthetic negative cases before any deployment; exact error messages and accepted legacy aliases remain compatibility concerns. No measured acceleration for this preflight version yet.


## Explicit read-only opt-in

The public load_course API accepts yaml_backend="bounded-auto", "bounded-python" or "bounded-c". The legacy default remains unchanged. CLI inspect, validate and course-export-json accept --yaml-backend with these values. No automatic policy change or Moodle publication switch. The complete MED.10 benchmark (run 47414875603, SHA 6066d688beeab0a8b7438a024324cffb46da3e40) matched the manifest SHA-256 991c90e0d0a6948ed4b512f7b53b1ca5c18d6009511ca974f754bd4db970a280 for 13 sections and 433 activities and measured 2.21291x median speedup; p95 estimate ratio 0.45988 (10 pairs, not a robust p95). That run used benchmark-only substitution; this commit exposes the same policy through explicit API selection and reruns the experiment. Legacy aliases intentionally remain supported only in legacy mode.
