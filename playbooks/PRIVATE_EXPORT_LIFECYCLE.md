# Private export lifecycle and deletion invariants

Apply to PDF, images, ICS, reports and other private local artifacts.

- Acquire immutable source data and provenance together from the authoritative repository using identifiers, not retained caller objects. Reject forged, missing or stale provenance at runtime; rebuilding and preview callbacks must preserve original provenance.
- Carry the generation through native generation, publication, share preparation and delayed share-return advertising. Recheck immediately before external handoff; cancel stale timers. Do not wait indefinitely for an external share sheet during deletion.
- Register ownership of native results before stale assertions or early returns. Drain active generation before final cleanup. Recover files created before JS registration after process termination.
- Use authoritative Android Context cache locations through prebuild-safe native integration. Verify production callers and autolinking, then compile and test on device. Never rely on test-only root injection, hardcoded storage paths or broad storage permissions.
- Limit discovery to owned directories and verified native/legacy filename patterns; preserve unrelated files. Distinguish unavailable cache from access failure. Do not promise deletion of externally shared copies.
- Distinguish absent, loaded, unreadable and malformed ownership metadata. Failed reads never authorize replacement writes. Serialize read-modify-write operations, preserve complete ownership on failed writes, block new generation on failed hydration and keep late artifacts recoverable. Do not clear ownership metadata before verifying corresponding artifacts absent.
- Report cleanup failures truthfully; release mutation gates and allow retry. Test normal operation after reset.
- Regression evidence must exercise production services and orchestrators with real temporary files or stateful filesystem adapters. Assert persisted metadata, actual file absence, native calls and ad calls. Include restart, failed read with working writes, malformed metadata, overlapping registrations, late native completion, failed publication, retry and unrelated-file preservation. Test production wiring, not merely injected configuration.
- For calculations use independent oracles and decision tables; distinguish actual duration, premium eligibility and monetary result. Validate actual template shift durations. Use timezone-independent synthetic calendar anchors and dispatch native widget updates only to the owning provider.

## Reference: Shift Calendar Phase 5 (2026-12-01)

Phase 5.13 target 87ad88e2202998a8cd4672be454528a6ba02fa3f: physical QA acceptable with conditions, native compilation passed, 79 Jest suites / 582 tests reported. B-05 remains formally open for consolidated pre-release audit. Process-death filesystem inspection blocked by release QA run-as restrictions; external ICS import and full widget picker reconfiguration matrix not verified. Packet capture NOT PASS; Google Play production ads disabled; signing skipped. Do not interpret physical acceptance as production release approval.
