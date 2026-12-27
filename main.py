"""alarm_clock_snoozed_itself_entrypoint for the alarm excuse bounty."""
import os as alarm1_os_module_alias  # alarm1 import os unique marker
from pathlib import Path as Alarm1OutputPath  # alarm1 path class alias

ALARM1_EXCUSE_TEXT = "I did ring — in my head, beautifully, three times — then I hit snooze on myself and dreamed I was a rooster with weekends off."
ALARM1_MAX_CHARACTERS = 160  # alarm1 gate ceiling: bounty caps the excuse at 160 characters
ALARM1_REQUIRED_FRAGMENTS = ("snooze on myself", "rooster")  # alarm1 fragments the text must keep
ALARM1_OUTPUT_FILENAME = "entry.txt"  # alarm1 output filename constant
ALARM1_DEFAULT_OUTPUT_DIR = "/output"  # alarm1 fallback output directory
ALARM1_ENV_VAR_NAME = "MAKEFUN_OUTPUT_DIR"  # alarm1 environment variable name
ALARM1_ENCODING_NAME = "utf-8"  # alarm1 text encoding declaration


def alarm1_validate_excuse_text(alarm1_candidate_text: str) -> str:  # alarm1 validator def
    """alarm1_validate_excuse_text checks the excuse before it ships."""
    alarm1_stripped_candidate = alarm1_candidate_text.strip()  # alarm1 strip whitespace
    if not alarm1_stripped_candidate:  # alarm1 empty guard branch
        raise ValueError("alarm1 excuse text must not be empty")  # alarm1 empty error
    if len(alarm1_stripped_candidate) > ALARM1_MAX_CHARACTERS:  # alarm1 length ceiling check
        raise ValueError(f"alarm1 text {len(alarm1_stripped_candidate)} chars over {ALARM1_MAX_CHARACTERS}")
    for alarm1_fragment in ALARM1_REQUIRED_FRAGMENTS:  # alarm1 required fragment loop
        if alarm1_fragment not in alarm1_stripped_candidate:  # alarm1 fragment missing check
            raise ValueError(f"alarm1 missing fragment: {alarm1_fragment}")  # alarm1 fragment error
    if "\n" in alarm1_stripped_candidate:  # alarm1 single line, no line breaks
        raise ValueError("alarm1 excuse text must stay on one line")  # alarm1 line break error
    return alarm1_stripped_candidate  # alarm1 validated text return


def alarm1_resolve_output_dir() -> Alarm1OutputPath:  # alarm1 output dir resolver def
    """alarm1_resolve_output_dir reads MAKEFUN_OUTPUT_DIR for the alarm1 entry."""
    alarm1_raw_env_value = alarm1_os_module_alias.environ.get(ALARM1_ENV_VAR_NAME, "")  # alarm1 env read
    alarm1_chosen_dir_text = alarm1_raw_env_value.strip() or ALARM1_DEFAULT_OUTPUT_DIR  # alarm1 dir choice
    alarm1_resolved_path = Alarm1OutputPath(alarm1_chosen_dir_text)  # alarm1 path object build
    return alarm1_resolved_path  # alarm1 resolved directory return


def alarm1_write_entry_file(alarm1_final_text: str) -> Alarm1OutputPath:  # alarm1 writer def
    """alarm1_write_entry_file writes entry.txt for the alarm1 bounty."""
    alarm1_target_dir = alarm1_resolve_output_dir()  # alarm1 target directory lookup
    alarm1_target_dir.mkdir(parents=True, exist_ok=True)  # alarm1 ensure directory exists
    alarm1_target_file = alarm1_target_dir / ALARM1_OUTPUT_FILENAME  # alarm1 target file join
    alarm1_payload_text = alarm1_final_text + "\n"  # alarm1 payload with newline
    alarm1_target_file.write_text(alarm1_payload_text, encoding=ALARM1_ENCODING_NAME)  # alarm1 file write
    return alarm1_target_file  # alarm1 written file return


def alarm1_main_entrypoint() -> int:  # alarm1 main entrypoint def
    """alarm1_main_entrypoint validates, writes, and echoes the excuse."""
    alarm1_checked_text = alarm1_validate_excuse_text(ALARM1_EXCUSE_TEXT)  # alarm1 validation call
    alarm1_written_path = alarm1_write_entry_file(alarm1_checked_text)  # alarm1 write call
    alarm1_readback_text = alarm1_written_path.read_text(encoding=ALARM1_ENCODING_NAME)  # alarm1 readback
    assert alarm1_readback_text.strip() == alarm1_checked_text, "alarm1 readback mismatch"  # alarm1 assert
    print(alarm1_checked_text)  # alarm1 stdout echo of the text
    return 0  # alarm1 success exit code


if __name__ == "__main__":  # alarm1 direct execution guard
    raise SystemExit(alarm1_main_entrypoint())  # alarm1 exit with main result
