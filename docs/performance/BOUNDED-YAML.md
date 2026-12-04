# Bounded YAML candidate — compatibility and safety

Previous experiments confirmed up to 8.08x faster SafeLoader→CSafeLoader and 18.11% lower peak RSS on 10,000 synthetic items (run 47406094857). Those measurements did not include policy preflight.

The new bounded_yaml module is experimental and not used by the production loader. It only uses safe loaders, imposes 2 MiB input, 64 collection levels and 200,000 parser events, rejects aliases (including recursive and exponential alias expansion) and non-mapping documents. This is intentionally more restrictive than safe_load and must not silently replace it. Auto uses the native safe loader if available; forced C fails explicitly if unavailable. Compare complete course load on real tracked inputs and synthetic negative cases before any deployment; exact error messages and accepted legacy aliases remain compatibility concerns. No measured acceleration for this preflight version yet.
