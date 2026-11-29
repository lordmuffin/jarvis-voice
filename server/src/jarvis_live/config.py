from functools import lru_cache
from pathlib import Path
from typing import Literal
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="JARVIS_LIVE_")

    database_url: str = "postgresql+asyncpg://jarvis:jarvis@localhost:5432/jarvis_live"
    # Apply Alembic migrations at startup. Off by default; `jarvis-live migrate` does the same
    # by hand. Run with a single replica: concurrent upgrades are not serialised.
    auto_migrate: bool = False
    log_level: str = "info"
    # Release channel this instance runs as: "live" (the stable instance) or e.g. "lab"
    # (the unstable one fed from main; server/deploy/README.md). Anything but "live" is
    # marked as such: in /healthz, the dashboard header and Gotify titles.
    environment: str = "live"
    data_dir: Path = Path("/data")
    # The family's shared apps list (JSON), behind the dashboard's ▦ switcher. Read once at
    # startup; unset or unreadable means no switcher. See jarvis_live/apps.py.
    apps_list_path: Path | None = None

    # Ingest
    ack_interval_ms: int = 250  # protocol requires an ack at least every 500 ms
    fsync_interval_s: float = 1.0
    status_interval_s: float = 5.0
    # Uploaded recordings (POST /v1/sessions/upload), decoded with ffmpeg.
    upload_max_mb: int = 500
    ffmpeg_path: str = "ffmpeg"

    # Web dashboard: built assets served at `/`. Unset: ./web/dist (the image), then the
    # repo's web/dist. No index.html there means the dashboard is simply not served.
    web_dist_dir: Path | None = None

    # Segmenter
    vad_aggressiveness: int = 2
    vad_frame_ms: int = 30
    segment_close_silence_ms: int = 700
    segment_max_ms: int = 15_000
    segment_overlap_ms: int = 500
    segment_min_speech_ms: int = 400

    # STT: one "<name> <endpoint> <model>" per line, same format as capture-pipeline.
    whisper_tiers: str = ""
    tier_probe_interval_s: float = 30.0
    stt_timeout_s: float = 60.0
    stt_prompt_chars: int = 200
    hallucination_phrases: list[str] = Field(
        default_factory=lambda: [
            "thank you for watching",
            "thanks for watching",
            "subtitles by",
            "subtitles by the amara.org community",
            "please subscribe",
            "like and subscribe",
        ]
    )
    hallucination_rms_threshold: float = 0.01  # normalized to full scale (0..1)
    duplicate_overlap_ratio: float = 0.5
    duplicate_similarity: float = 0.8
    # Max stream time a mic segment waits for the system channel to settle before the
    # duplicate guard is applied anyway.
    duplicate_hold_ms: int = 20_000

    # Diarization sidecar (pyannote on the Spark). Empty URL: no speaker pass, as before.
    diarize_url: str = ""
    # The pass after a session ends may take max(min, ratio x recording length) seconds; past
    # that the session goes on with the undiarized transcript.
    diarize_timeout_min_s: float = 60.0
    diarize_timeout_ratio: float = 0.3
    # An enrolled voice is recognised at this cosine similarity, and only if it beats the next
    # best enrolled voice by the margin. Depends on the embedding model: tune in Phase 0.
    speaker_match_threshold: float = 0.6
    speaker_match_margin: float = 0.05
    # Provisional speakers while a session streams (needs the sidecar). A clip shorter than the
    # minimum is not embedded: short speech gives unreliable prints. Voices closer than the
    # cluster threshold are one speaker. Labels wait in a queue of at most `queue` clips (more
    # are dropped), and the end of a session waits `drain_s` for them.
    speaker_live_min_ms: int = 1000
    speaker_live_cluster_threshold: float = 0.5
    speaker_live_queue: int = 16
    speaker_live_drain_s: float = 5.0

    # LLM (LiteLLM's OpenAI-compatible API). Empty base URL disables the copilot and finalizer.
    litellm_base_url: str = ""
    litellm_api_key_file: Path | None = None
    copilot_model: str = "fast"
    final_model: str = "heavy"
    copilot_timeout_s: float = 60.0
    final_timeout_s: float = 600.0
    # Off: a reasoning model can spend the whole completion budget thinking and write no note.
    final_thinking: bool = False

    # Copilot loop
    copilot_poll_s: float = 1.0
    copilot_min_segments: int = 3
    copilot_max_wait_s: float = 25.0
    copilot_window_s: float = 480.0
    copilot_max_related: int = 3
    suggestion_default_ttl_s: int = 120

    # Vault context (read-only clone of the Obsidian vault; index lives on local disk)
    vault_clone_dir: Path | None = None
    index_dir: Path = Path("/tmp/jarvis-live-index")  # noqa: S108
    vault_name: str = "Notes"
    vault_exclude_globs: list[str] = Field(default_factory=list)
    vault_refresh_interval_s: float = 600.0

    # Finalizer
    outbox_dir: Path | None = None  # default: <data_dir>/outbox
    final_filename_template: str = "{date} - {slug}.md"  # the vault inbox style
    final_max_input_tokens: int = 24_000
    final_window_s: float = 1200.0
    # On startup, finalize sessions left in `finalizing` that ended within this window. Older
    # ones (e.g. from before the finalizer existed) are left alone. 0 disables recovery.
    finalize_recover_max_age_s: float = 86_400.0
    watchdog_interval_s: float = 10.0  # idle sessions, STT outage, SLO checks
    idle_end_s: float = 600.0  # end a live session after this long without audio
    # A producer that dropped without `end` (a phone in a tunnel) is given this long to come back
    # and replay its buffer before the idle watchdog ends the session.
    producer_gone_grace_s: float = 2_700.0
    # A live session counts as streaming while a producer is connected and audio arrived
    # within this window; otherwise viewers show it as offline.
    streaming_stale_s: float = 10.0
    # The owner's zone: the date voice, the ask and the copilot name, reminder times, note
    # filenames and `created`. Checked at startup, so a typo fails the pod, not every request.
    timezone: str = "UTC"

    # Gotify (no-op unless both are set)
    gotify_url: str = ""
    gotify_token_file: Path | None = None
    public_base_url: str = ""
    # A tier answers its health probe yet nothing transcribes for this long: an alert. No tier
    # answering is Whisper being away, which is expected and never alerts.
    stt_outage_notify_s: float = 120.0
    # A session's kept audio is tried again this long after a failed attempt.
    stt_backfill_retry_s: float = 300.0

    # SLOs on the live path (see slo.py). A breach is sustained when the signal's p95 over
    # `slo_window_s` exceeds its limit with at least `slo_min_samples` samples; it re-arms after
    # `slo_clear_s` without one. Limits are the 2026-10-09 handoff's latency budget.
    slo_enabled: bool = True
    slo_window_s: float = 300.0
    slo_min_samples: int = 8
    slo_clear_s: float = 600.0
    slo_authoritative_p95_s: float = 5.0  # segment cut -> published (dup-guard hold excluded)
    slo_stt_p95_s: float = 4.0  # one Whisper request, per tier
    # Not the handoff's: the replan of 2026-11-02. The copilot does not stream and cycles at most
    # every 25 s, so a note 15 s late is still a useful note (docs/plans/fast-tier.md).
    slo_copilot_roundtrip_p95_s: float = 15.0
    slo_copilot_staleness_p95_s: float = 35.0  # handoff: notes refresh in 25-35 s
    slo_finalize_s: float = 120.0  # handoff: final note within 2 min of stop

    # Prometheus scrape port, separate from the app port (which the Ingress routes). 0: off.
    metrics_port: int = 0

    # Streams pushed in over SRT or RTMP (OBS, phones) through MediaMTX become live sessions
    # (streams/ingest.py, docs/obs.md). Off in base; lab turns it on.
    streams_enabled: bool = False
    # MediaMTX's auth hook (authHTTPAddress). Its own port: never the app port the Ingress routes.
    streams_auth_port: int = 9101
    streams_mediamtx_api: str = "http://jarvis-live-mediamtx:9997"
    streams_mediamtx_rtsp: str = "rtsp://jarvis-live-mediamtx:8554"
    # This server's own app port, where the ingest connects as a producer.
    streams_self_url: str = "http://127.0.0.1:8080"
    # A publisher away this long has stopped: the session ends. Back sooner: the same session.
    # OBS's reconnect backoff took 63-65 s to get back after a 30 s Wi-Fi drop (lab, 2026-11-03),
    # so 60 s split one stream into several. Also how long after Stop the final note starts.
    streams_stop_grace_s: float = 180.0
    streams_max: int = 8  # concurrent streams; a publish beyond this is refused

    # Sign-in with Pocket-ID (OIDC). Unset issuer: no web sign-in; device tokens still work.
    # The redirect URI is <public_base_url>/auth/callback.
    oidc_issuer: str = ""
    oidc_client_id: str = ""
    oidc_client_secret_file: Path | None = None
    oidc_admin_group: str = ""  # members are admins (see every user's sessions)
    # Comma-separated groups; if set, only their members may sign in.
    oidc_allowed_groups: str = ""
    # The first sign-in with this (verified) email claims the owner account: every device and
    # session from before there were users. See also `jarvis-live claim-owner`.
    owner_email: str = ""
    login_session_days: int = 30

    # Retention
    audio_retention_days: int = 90
    # A soft-deleted session is deleted for good (rows, audio, note) after this many days;
    # 0 skips the trash. Separate from ``audio_retention_days``, which only drops old audio.
    trash_retention_days: int = 30

    # Backups (`jarvis-live backup`, a CronJob). The directory holds the dumps and the
    # recordings manifest; the server reads last_success.json from it to notice a backup that
    # stopped (reported on /healthz and once a day on Gotify). Unset: backups are not configured.
    backup_dir: Path | None = None
    backup_max_age_s: float = 129_600.0  # 36 h: a nightly job plus a missed night's slack
    retention_interval_s: float = 86_400.0

    # Publishing finished notes to the Obsidian vault's git repo, one branch + PR per session,
    # through the GitHub REST API (no git binary, no clone). Off unless both the repo
    # ("owner/name") and the token file are set. The token needs Contents and Pull requests
    # read+write on that repo.
    publish_repo: str = ""
    github_token_file: Path | None = None
    github_api: str = "https://api.github.com"
    # "forgejo": publish to the same repo on ``forgejo_url`` instead (PRs on Forgejo), with a
    # token that has write:repository, in ``publish_forgejo_token_file``.
    publish_provider: Literal["github", "forgejo"] = "github"
    publish_forgejo_token_file: Path | None = None
    publish_base_branch: str = "main"
    publish_subdir: str = "00 Inbox/AI Output"  # vault folder the outbox maps onto
    publish_branch_prefix: str = "jarvis-live/"
    publish_merge_method: Literal["squash", "merge", "rebase"] = "squash"
    publish_committer_name: str = "jarvis-live"
    publish_committer_email: str = "jarvis-live@apj.dev"
    # Pick up PRs merged or closed on GitHub. 0 disables the loop (the dashboard still syncs).
    publish_reconcile_interval_s: float = 300.0

    # Work items: ideas spoken in the owner's and admins' sessions become draft Claude Code
    # prompts to review (see workitems/). Only repos listed here can be targeted: one
    # "owner/name  description" per line; the description helps the LLM pick.
    work_items_enabled: bool = False
    # Action proposals: things the copilot proposes to DO (a task, a vault append, a reminder, a
    # PR comment). Every one waits for the owner's approval (see actions/).
    actions_enabled: bool = False
    actions_ttl_days: int = 14  # an unreviewed proposal expires (and never executes)
    # Approving a task or append opens a PR on the vault repo (publish_*). True also merges it,
    # when it changes only the approved file; False stops at the open PR.
    actions_vault_merge: bool = True
    actions_work_tracker_path: str = "20 Areas/Personal/Work Tracker.md"
    reminder_poll_s: float = 15.0  # how often due reminders are looked for
    actions_tracker_section: str = "Needs Triage"  # where proposed tasks land on the board
    # Requests spoken to Jarvis during a recording (docs/plans/voice-commands.md).
    voice_enabled: bool = False
    voice_pi_enabled: bool = False  # offer Pi sessions: needs dpi_base_url and its token
    voice_model: str = ""  # empty: the copilot model
    voice_timeout_s: float = 30.0
    voice_settle_s: float = 10.0  # quiet that ends a request
    voice_max_s: float = 90.0  # the longest request
    # Hold to ask (docs/plans/voice-push-to-talk.md): on wherever voice is, never local-only.
    voice_ask_timeout_s: float = 20.0  # an answer later than this has lost its point
    voice_ask_window_s: float = 180.0  # transcript an answer may draw on
    voice_ask_preroll_ms: int = 300  # audio kept from before the key, so the first word survives
    voice_ask_tail_ms: int = 400  # how long to wait for the frame carrying the release
    voice_ask_max_s: float = 30.0  # the longest hold
    voice_ask_max_words: int = 40  # a reply is cut to this, on a sentence where one fits
    # The owner's asks also read their Notes vault (docs/plans/voice-ask-vault.md). Kept small:
    # long prompts at a steady rate have OOMed the small model, so do not raise these.
    voice_ask_vault_enabled: bool = True
    voice_ask_vault_notes: int = 3  # passages, one per note
    voice_ask_vault_chars: int = 1500  # passage text in all
    voice_ask_vault_timeout_s: float = 1.0  # a slower search is no notes, not a slower answer
    work_repos: str = ""
    # The prompt template. Unset: /app/prompts/templates/work-item.md (the image), then the
    # repo's prompts/templates/work-item.md.
    work_template: Path | None = None
    # Close approved items whose PR merged on Forgejo. "work repo  forgejo owner/name" per line:
    # only these are looked up. Other repos, or no URL or token: only Mark Done closes items.
    forgejo_url: str = ""
    forgejo_token_file: Path | None = None  # read:repository
    work_forgejo_repos: str = ""
    work_pr_poll_s: float = 300.0  # 0 disables
    ideas_model: str = ""  # empty: the copilot model
    ideas_timeout_s: float = 120.0
    # A pass runs after this many new final segments, or this long after the first new one.
    ideas_min_new_segments: int = 4
    ideas_interval_s: float = 120.0
    ideas_overlap_s: float = 60.0  # transcript before the last pass shown again, for context
    ideas_max_lines: int = 400  # newest lines kept if the LLM was down for a long stretch

    # Dispatch: approved work items run as headless Claude Code, one Kubernetes Job and one
    # git worktree each, in this pod's namespace (dispatch/). Off unless enabled.
    dispatch_enabled: bool = False
    # Repos a dispatch may target; empty means the work repos. Lab narrows it to a sandbox.
    dispatch_repos: str = ""
    # The runner image. Unset: the runner built from this server's commit (GIT_SHA).
    dispatch_image: str = ""
    # The Secret (kubernetes.io/dockerconfigjson) the Job pulls the runner image with:
    # git.apj.dev needs sign-in to pull. Empty: no imagePullSecrets.
    dispatch_image_pull_secret: str = "jarvis-live-registry-pull"
    git_sha: str = ""  # baked into the image at build time
    dispatch_model: str = "claude-sonnet-5-5"
    dispatch_max_concurrent: int = 1  # runs share the Claude subscription's usage limits
    dispatch_deadline_s: int = 3600
    dispatch_poll_s: float = 15.0
    dispatch_namespace: str = ""  # empty: the pod's own (the service account's namespace)
    dispatch_oauth_secret: str = "claude-oauth"  # Secret (key `password`) with the setup-token
    dispatch_mirror_pvc: str = "jarvis-dispatch-mirrors"
    dispatch_postgres_image: str = "postgres:16.4-alpine"  # test database for each run
    dispatch_node_selector: str = "kubernetes.io/arch=amd64"  # "key=value,key=value"
    github_app_id: str = ""
    github_app_installation_id: str = ""
    github_app_key_file: Path | None = None

    # Homelab Q&A (jarvis_live/homelab/): POST /v1/homelab/ask forwards a device's question to
    # Pi Durable's persistent `jarvis` session and returns its answer. Empty base URL: the
    # route always returns the fallback phrase, so lab can run with no backend wired up.
    dpi_base_url: str = ""
    dpi_token_file: Path | None = None
    dpi_session: str = "jarvis"
    dpi_wait_ms: int = 60_000
    dpi_model: str = "qwen3.8-flash-next"  # for sessions started on the owner's behalf
    dpi_work_cwd: str = "/var/lib/dpi/work"

    @staticmethod
    def _repo_list(text: str) -> dict[str, str]:
        repos: dict[str, str] = {}
        for raw in text.splitlines():
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            name, *rest = line.split(None, 1)
            repos[name] = rest[0].strip() if rest else ""
        return repos

    @property
    def work_repo_allowlist(self) -> dict[str, str]:
        """``owner/name`` -> description, in the order given."""
        return self._repo_list(self.work_repos)

    @property
    def work_forgejo_repo_map(self) -> dict[str, str]:
        """Work repo -> the same repo's ``owner/name`` on Forgejo."""
        return self._repo_list(self.work_forgejo_repos)

    @property
    def dispatch_repo_allowlist(self) -> dict[str, str]:
        return self._repo_list(self.dispatch_repos) or self.work_repo_allowlist

    @property
    def dispatch_runner_image(self) -> str:
        if self.dispatch_image:
            return self.dispatch_image
        sha = self.git_sha.strip()
        return f"git.apj.dev/lordmuffin/jarvis-dispatch-runner:sha-{sha[:7]}" if sha else ""

    @property
    def notify_title_prefix(self) -> str:
        return f"[{self.environment.upper()}] "

    @property
    def publish_enabled(self) -> bool:
        if self.publish_provider == "forgejo":
            return bool(self.publish_repo and self.forgejo_url and self.publish_forgejo_token_file)
        return bool(self.publish_repo and self.github_token_file)

    @field_validator("environment")
    @classmethod
    def _channel_name(cls, v: str) -> str:
        v = v.strip().lower()
        if not v:
            raise ValueError("environment must not be empty")
        return v

    @field_validator("timezone")
    @classmethod
    def _known_zone(cls, v: str) -> str:
        try:
            ZoneInfo(v)
        except (ZoneInfoNotFoundError, ValueError) as e:
            raise ValueError(f"timezone {v!r} is not an IANA zone, e.g. America/Chicago") from e
        return v

    @field_validator("publish_subdir")
    @classmethod
    def _vault_relative(cls, v: str) -> str:
        v = v.strip().strip("/")
        if any(p in {".", ".."} for p in v.split("/")):
            raise ValueError("publish_subdir must stay inside the repository")
        return v

    @field_validator("publish_repo")
    @classmethod
    def _owner_slash_name(cls, v: str) -> str:
        v = v.strip()
        if v and (v.count("/") != 1 or not all(v.split("/"))):
            raise ValueError('publish_repo is "owner/name"')
        return v

    @field_validator("work_repos", "dispatch_repos", "work_forgejo_repos")
    @classmethod
    def _repo_lines(cls, v: str) -> str:
        for raw in v.splitlines():
            name = (raw.split(None, 1) or [""])[0]
            bad = name.count("/") != 1 or not all(name.split("/"))
            if name and not name.startswith("#") and bad:
                raise ValueError(f'"{name}" is not "owner/name"')
        return v

    @field_validator("database_url")
    @classmethod
    def _asyncpg_driver(cls, v: str) -> str:
        """Only asyncpg is installed; a bare ``postgresql://`` would make SQLAlchemy ask for
        psycopg. Accept the plain libpq-style URL that CNPG and most tooling hand out."""
        for plain in ("postgresql://", "postgres://"):
            if v.startswith(plain):
                return "postgresql+asyncpg://" + v[len(plain) :]
        return v


@lru_cache
def get_settings() -> Settings:
    return Settings()
