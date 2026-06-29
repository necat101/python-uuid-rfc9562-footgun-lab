#!/usr/bin/env python3
"""Generate deterministic synthetic UUID test cases (RFC 9562 / Python 3.14 uuid).

No real user IDs, session IDs, order IDs, device IDs, database rows,
logs, telemetry, account data, request IDs, MAC addresses, or host identifiers.
All fake: example_user, test_order, fictional_event, toy_session, demo_invoice,
sample_message, synthetic_trace, example_note.
"""
import json, random, uuid
random.seed(42)

cases = []

def add(cid, category, record_name, context, tags, expected, **kwargs):
    case = {
        "id": cid,
        "category": category,
        "record_name": record_name,
        "context": context,
        "tags": tags,
        "expected": expected,
    }
    case.update(kwargs)
    cases.append(case)

# ── UUIDv4 random ──────────────────────────────────
add("U001", "uuid4_random", "example_user",
    "uuid_generation", ["uuid4_random"], "success",
    expected_version=4)
add("U002", "uuid4_random", "test_order",
    "uuid_generation", ["uuid4_random"], "success",
    expected_version=4)

# ── UUIDv1 privacy caveat ──────────────────────────
add("U003", "uuid1_privacy", "fictional_event",
    "uuid_privacy_caveat", ["uuid1_privacy", "privacy_caveat"], "success",
    expected_version=1,
    privacy_caveat="node/time/clock_seq exposed – do not use real host")

# ── UUIDv6 ─────────────────────────────────────────
add("U004", "uuid6_time_ordered", "toy_session",
    "uuid_generation", ["uuid6_time_ordered"], "success",
    expected_version=6)
add("U005", "uuid6_time_ordered", "demo_invoice",
    "uuid_version_marker", ["uuid6_time_ordered"], "success",
    expected_version=6)

# ── UUIDv7 ─────────────────────────────────────────
add("U006", "uuid7_unix_time", "sample_message",
    "uuid_generation", ["uuid7_unix_time"], "success",
    expected_version=7)
add("U007", "uuid7_unix_time", "synthetic_trace",
    "uuid_generation", ["uuid7_unix_time"], "success",
    expected_version=7)
add("U008", "uuid7_unix_time", "example_note",
    "uuid_time_field_observer", ["uuid7_unix_time","time_field_observer"], "success",
    expected_version=7)

# ── UUIDv8 ─────────────────────────────────────────
add("U009", "uuid8_custom", "example_user",
    "uuid_generation", ["uuid8_custom"], "success",
    expected_version=8,
    custom_fields={"a":0x12345678,"b":0x9abc,"c":0xdef0})
add("U010", "uuid8_custom", "test_order",
    "uuid_version_marker", ["uuid8_custom","custom_uuid8_field_caveat"], "success",
    expected_version=8)

# ── NIL / MAX ──────────────────────────────────────
add("U011", "nil_uuid", "fictional_event",
    "uuid_boundary_value", ["nil_uuid"], "success",
    expected_version=None,
    nil_value="00000000-0000-0000-0000-000000000000")
add("U012", "max_uuid", "toy_session",
    "uuid_boundary_value", ["max_uuid"], "success",
    expected_version=None,
    max_value="ffffffff-ffff-ffff-ffff-ffffffffffff")

# ── String parsing ─────────────────────────────────
add("U013", "string_parse", "demo_invoice",
    "uuid_parsing", ["string_parse"], "success",
    input_uuid_text="019f1180-6d9a-74c3-a123-456789abcdef",
    parse_format="lowercase_hex")
add("U014", "string_parse", "sample_message",
    "uuid_parsing", ["string_parse"], "success",
    input_uuid_text="019F1180-6D9A-74C3-A123-456789ABCDEF",
    parse_format="uppercase_hex")
add("U015", "string_parse", "synthetic_trace",
    "uuid_parsing", ["string_parse"], "success",
    input_uuid_text="{019f1180-6d9a-74c3-a123-456789abcdef}",
    parse_format="braces")
add("U016", "urn_parse", "example_note",
    "uuid_parsing", ["urn_parse"], "success",
    input_uuid_text="urn:uuid:019f1180-6d9a-74c3-a123-456789abcdef",
    parse_format="urn")
add("U017", "string_parse", "example_user",
    "uuid_parsing", ["string_parse"], "success",
    input_uuid_text="019f11806d9a74c3a123456789abcdef",
    parse_format="hex_no_hyphens")

# ── Invalid parse ──────────────────────────────────
add("U018", "invalid_input", "test_order",
    "uuid_parsing", ["invalid_input"], "error",
    input_uuid_text="not-a-uuid-at-all",
    expected_error="ValueError")
add("U019", "invalid_input", "fictional_event",
    "uuid_parsing", ["invalid_input"], "error",
    input_uuid_text="019f1180-6d9a-74c3-a123-456789ab",  # too short
    expected_error="ValueError")
add("U020", "invalid_input", "toy_session",
    "uuid_parsing", ["invalid_input"], "error",
    input_uuid_text="gggggggg-gggg-gggg-gggg-gggggggggggg",  # non-hex
    expected_error="ValueError")

# ── Bytes / int round-trip ─────────────────────────
add("U021", "bytes_roundtrip", "demo_invoice",
    "uuid_parsing", ["bytes_roundtrip"], "success",
    input_uuid_text="019f1180-6d9a-74c3-a123-456789abcdef")
add("U022", "bytes_le_caveat", "sample_message",
    "uuid_parsing", ["bytes_le_caveat"], "success",
    input_uuid_text="019f1180-6d9a-74c3-a123-456789abcdef",
    caveat="bytes_le is little-endian – not the same as bytes")
add("U023", "int_roundtrip", "synthetic_trace",
    "uuid_parsing", ["int_roundtrip"], "success",
    input_uuid_text="019f1180-6d9a-74c3-a123-456789abcdef")

# ── Version / variant observation ──────────────────
add("U024", "version_observer", "example_note",
    "uuid_version_marker", ["version_observer","uuid4_random"], "success",
    expected_version=4)
add("U025", "version_observer", "example_user",
    "uuid_version_marker", ["version_observer","uuid7_unix_time"], "success",
    expected_version=7)
add("U026", "version_observer", "test_order",
    "uuid_version_marker", ["version_observer","uuid6_time_ordered"], "success",
    expected_version=6)
add("U027", "version_observer", "fictional_event",
    "uuid_version_marker", ["version_observer","uuid8_custom"], "success",
    expected_version=8)
add("U028", "variant_observer", "toy_session",
    "uuid_version_marker", ["variant_observer"], "success",
    expected_variant="RFC 4122 / RFC 9562")

# ── Time field observation ─────────────────────────
add("U029", "time_field_observer", "demo_invoice",
    "uuid_time_field_observer", ["time_field_observer","uuid7_unix_time"], "success",
    expected_version=7)
add("U030", "time_field_observer", "sample_message",
    "uuid_time_field_observer", ["time_field_observer","uuid6_time_ordered"], "success",
    expected_version=6)
add("U031", "time_field_observer", "synthetic_trace",
    "uuid_time_field_observer", ["time_field_observer","uuid1_privacy"], "success",
    expected_version=1)
add("U032", "time_field_observer", "example_note",
    "uuid_time_field_observer", ["time_field_observer","uuid4_random"], "success",
    expected_version=4,
    caveat="uuid4 has no meaningful timestamp")

# ── Ordering caveats ───────────────────────────────
add("U033", "local_ordering", "example_user",
    "uuid_ordering", ["local_ordering","uuid7_unix_time"], "success",
    expected_version=7)
add("U034", "lexical_ordering", "test_order",
    "uuid_ordering", ["lexical_ordering","uuid7_unix_time"], "success",
    expected_version=7)
add("U035", "local_ordering", "fictional_event",
    "uuid_ordering", ["local_ordering"], "success")
add("U036", "ordering_caveat", "toy_session",
    "uuid_ordering", ["ordering_caveat","clock_caveat"], "success",
    caveat="ordering caveat when timestamps are equal or close")
add("U037", "ordering_caveat", "demo_invoice",
    "uuid_ordering", ["ordering_caveat","clock_caveat"], "success",
    caveat="ordering across processes or machines not tested")
add("U038", "ordering_caveat", "sample_message",
    "uuid_ordering", ["ordering_caveat","clock_caveat"], "success",
    caveat="clock rollback / NTP not simulated")

# ── Collision caveat ───────────────────────────────
add("U039", "collision_caveat", "synthetic_trace",
    "external_truth_not_tested", ["collision_caveat","uuid4_random"], "success",
    expected_version=4,
    caveat="collision not observed in small local sample – probability not proven")

# ── Name-based UUIDs ───────────────────────────────
add("U040", "name_based_determinism", "example_note",
    "uuid_generation", ["name_based_determinism","uuid3_name_based"], "success",
    namespace="NAMESPACE_DNS",
    name_input="example.com",
    expected_version=3)
add("U041", "name_based_determinism", "example_user",
    "uuid_generation", ["name_based_determinism","uuid5_name_based"], "success",
    namespace="NAMESPACE_DNS",
    name_input="example.com",
    expected_version=5)
add("U042", "namespace_caveat", "test_order",
    "uuid_generation", ["namespace_caveat","uuid3_name_based","uuid5_name_based"], "success",
    caveat="namespace mismatch for uuid3/uuid5 yields different UUIDs")

# ── Regex detector ─────────────────────────────────
add("U043", "regex_detector", "fictional_event",
    "uuid_parsing", ["regex_detector"], "success",
    input_uuid_text="019f1180-6d9a-74c3-a123-456789abcdef")
add("U044", "regex_false_positive", "toy_session",
    "uuid_parsing", ["regex_detector","regex_false_positive","naive_negative"], "success",
    input_uuid_text="zzzzzzzz-zzzz-zzzz-zzzz-zzzzzzzzzzzz",
    expected_regex_match=False)

# ── Naive misconception markers ────────────────────
add("U045", "naive_negative", "demo_invoice",
    "uuid_version_marker", ["naive_negative"], "success",
    misconception="all UUID versions are replacements – false")
add("U046", "naive_negative", "sample_message",
    "uuid_version_marker", ["naive_negative"], "success",
    misconception="uuid7 is always better than uuid4 – false")
add("U047", "naive_negative", "synthetic_trace",
    "uuid_ordering", ["naive_negative","ordering_caveat"], "success",
    misconception="UUID string order always equals creation order – false")
add("U048", "naive_negative", "example_note",
    "uuid_time_field_observer", ["naive_negative"], "success",
    misconception="UUID contains secure timestamp truth – false")
add("U049", "security_token_negative", "example_user",
    "external_truth_not_tested", ["security_token_negative","naive_negative"], "success",
    caveat="UUID is NOT an authentication token")

# ── Tempdir / serialization / misc ─────────────────
add("U050", "tempdir_misuse_caveat", "test_order",
    "uuid_serialization", ["tempdir_misuse_caveat"], "success",
    caveat="UUID-suffixed temp paths ≠ tempfile APIs")
add("U051", "database_locality_not_tested", "fictional_event",
    "external_truth_not_tested", ["database_locality_not_tested"], "success",
    caveat="fake database-key locality – no database benchmark")
add("U052", "json_serialization", "toy_session",
    "uuid_serialization", ["json_serialization"], "success",
    input_uuid_text="019f1180-6d9a-74c3-a123-456789abcdef")
add("U053", "csv_preservation", "demo_invoice",
    "uuid_serialization", ["csv_preservation"], "success",
    input_uuid_text="019f1180-6d9a-74c3-a123-456789abcdef")
add("U054", "binary_representation_caveat", "sample_message",
    "uuid_serialization", ["binary_representation_caveat"], "success",
    input_uuid_text="019f1180-6d9a-74c3-a123-456789abcdef")
add("U055", "uuid8_custom", "synthetic_trace",
    "uuid_version_marker", ["uuid8_custom","custom_uuid8_field_caveat"], "success",
    expected_version=8,
    custom_fields={"a":0xdeadbeef,"b":0xcafe,"c":0xbabe},
    caveat="uuid8 invalid argument negative case – tested in method")

print(f"Generated {len(cases)} cases")
with open("cases.json", "w") as f:
    json.dump(cases, f, indent=2)
print(f"Wrote cases.json")
