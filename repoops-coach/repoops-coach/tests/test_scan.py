from repoops_coach.scanner import scan_directory


def test_scan_directory(tmp_path):
    """Test scanning a directory with nested files and various extensions."""
    # Create test structure:
    # tmp_path/
    #   file1.txt (10 bytes)
    #   file2.py (20 bytes)
    #   noext (5 bytes)
    #   subdir/
    #     file3.txt (15 bytes)

    (tmp_path / "file1.txt").write_text("a" * 10)
    (tmp_path / "file2.py").write_text("b" * 20)
    (tmp_path / "noext").write_text("c" * 5)

    subdir = tmp_path / "subdir"
    subdir.mkdir()
    (subdir / "file3.txt").write_text("d" * 15)

    result = scan_directory(str(tmp_path))

    assert result["file_count"] == 4
    assert result["total_bytes"] == 50
    assert result["extensions"] == {".txt": 2, ".py": 1, "": 1}


def test_scan_empty_directory(tmp_path):
    """Test scanning an empty directory."""
    result = scan_directory(str(tmp_path))

    assert result["file_count"] == 0
    assert result["total_bytes"] == 0
    assert result["extensions"] == {}


def test_scan_ignores_pycache(tmp_path):
    """Test that __pycache__ directories are ignored."""
    # Create a normal file
    (tmp_path / "real.py").write_text("x" * 10)

    # Create __pycache__ with a .pyc file
    pycache = tmp_path / "__pycache__"
    pycache.mkdir()
    (pycache / "fake.pyc").write_text("y" * 20)

    result = scan_directory(str(tmp_path))

    # Should only count real.py, not fake.pyc
    assert result["file_count"] == 1
    assert result["total_bytes"] == 10
    assert result["extensions"] == {".py": 1}
