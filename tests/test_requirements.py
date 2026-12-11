from ayewo.requirements import parse_requirements


def test_check_that_requirements_with_explicit_ids_are_read_in_every_list_format():
    text = """# Heading REQ-999: ignored because it is a heading
- REQ-001: First requirement.
- **FR-12** Second requirement
NFR_3. Third requirement
1. us 4) Fourth requirement
"""
    reqs = parse_requirements(text)
    assert [(r.id, r.text) for r in reqs] == [
        ("REQ-001", "First requirement."),
        ("FR-12", "Second requirement"),
        ("NFR-3", "Third requirement"),
        ("US-4", "Fourth requirement"),
    ]
    assert reqs[0].line == 2


def test_check_that_shall_and_must_bullets_without_ids_get_numbered_ids():
    text = """Intro paragraph that shall be ignored because it is not a list item.
- The system shall log every login.
- A nice to have feature
* Users must reset passwords every 90 days.
2. The API will return JSON.
"""
    reqs = parse_requirements(text)
    assert [r.id for r in reqs] == ["REQ-001", "REQ-002", "REQ-003"]
    assert reqs[1].text.startswith("Users must reset")


def test_check_that_new_ids_skip_existing_ones_and_duplicate_ids_are_dropped():
    text = (
        "- REQ-001: Explicit one.\n- The system shall do more.\n- REQ-001: Duplicate id ignored.\n"
    )
    assert [r.id for r in parse_requirements(text)] == ["REQ-001", "REQ-002"]


def test_check_that_the_example_spec_yields_14_requirements(spec_path):
    reqs = parse_requirements(spec_path.read_text())
    assert len(reqs) == 14
    assert reqs[-1].id == "REQ-014"
