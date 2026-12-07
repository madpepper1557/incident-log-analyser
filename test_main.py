from main import analyse_logs

def test_sample_log_counts(tmp_path):
    log_file = tmp_path / "test.log"

    log_file.write_text(
        "2026-12-03 10:00:00 INFO orders Order received\n"
        "2026-12-03 10:00:01 ERROR database Connection timed out\n"
        "2026-12-03 10:00:02 ERROR database Connection timed out\n",
        encoding="utf-8",
    )

    results = analyse_logs(log_file)
    assert results["total"] == 3
    assert results["info_count"] == 1
    assert results["error_count"] == 2
    assert results["skipped_count"] == 0
    assert results["errors_by_service"] == {"database": 2}

def test_empty_log(tmp_path):
    empty_log_file = tmp_path / "empty.log"

    empty_log_file.write_text("", encoding="utf-8")
    results = analyse_logs(empty_log_file)

    assert results["total"] == 0
    assert results["info_count"] == 0
    assert results["error_count"] == 0
    assert results["skipped_count"] == 0
    assert results["errors_by_service"] == {}

def test_skips_invalid_lines(tmp_path):
    invalid_lines_log_file = tmp_path / "invalid.log"

    invalid_lines_log_file.write_text(
        "2026-12-03 10:00:00 INFO orders Order received\n"
        "\n"
        "something went wrong\n"
        "2026-12-03 10:00:01 ERROR database Connection timed out\n",
        encoding="utf-8",
    )


    results = analyse_logs(invalid_lines_log_file)
    assert results["total"] == 2
    assert results["info_count"] == 1
    assert results["error_count"] == 1
    assert results["skipped_count"] == 2
    assert results["errors_by_service"] == {"database": 1}

def test_invalid_severity(tmp_path):
    test_invalid_severity_log_file = tmp_path / "not_a_log.log"

    test_invalid_severity_log_file.write_text("this is definitely not a log", encoding="utf-8")

    results = analyse_logs(test_invalid_severity_log_file)
    assert results["total"] == 0
    assert results["info_count"] == 0
    assert results["error_count"] == 0
    assert results["skipped_count"] == 1
    assert results["errors_by_service"] == {}
    


