"""Monday Ate My Alarm: one funny excuse line, at most 160 characters."""

import os
import stat

# Revision 2: keep the escalating trio, add a payoff tag naming Monday
# as the new boss of the house so the excuse lands without any context.
LINE = (
    "My alarm quit, my keys eloped with the couch cushions, and my "
    "patience called in sick — Monday is running this household now."
)


def output_path():
    """Prefer the grader's output dir, then /output, then ./output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir and os.path.isdir(env_dir) and os.access(env_dir, os.W_OK):
        return os.path.join(env_dir, "entry.txt")
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main():
    assert "\n" not in LINE, "must be exactly one line"
    assert len(LINE) <= 160, f"line is {len(LINE)} chars, over 160"
    for beat in ("alarm", "keys", "patience", "Monday"):
        assert beat in LINE, f"missing story beat: {beat}"
    assert LINE.endswith("."), "excuse should end as a complete sentence"
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)
    print(f"chars={len(LINE)} mode={oct(stat.S_IMODE(os.stat(path).st_mode))} path={path}")


if __name__ == "__main__":
    main()
