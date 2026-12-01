# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from datetime import datetime
from typing_extensions import Literal, TypeAlias

from ..._models import BaseModel

__all__ = [
    "MeetingReplaceMeetingByIDResponse",
    "Data",
    "DataAIConfig",
    "DataAIConfigSummarization",
    "DataAIConfigTranscription",
    "DataRecordingConfig",
    "DataRecordingConfigAudioConfig",
    "DataRecordingConfigLiveStreamingConfig",
    "DataRecordingConfigRealtimekitBucketConfig",
    "DataRecordingConfigStorageConfig",
    "DataRecordingConfigStorageConfigUnionMember0",
    "DataRecordingConfigStorageConfigUnionMember1",
    "DataRecordingConfigStorageConfigUnionMember2",
    "DataRecordingConfigStorageConfigUnionMember3",
    "DataRecordingConfigStorageConfigUnionMember4",
    "DataRecordingConfigStorageConfigUnionMember5",
    "DataRecordingConfigVideoConfig",
    "DataRecordingConfigVideoConfigWatermark",
    "DataRecordingConfigVideoConfigWatermarkSize",
    "DataSip",
]


class DataAIConfigSummarization(BaseModel):
    """Summary Config"""

    summary_type: Optional[
        Literal[
            "general",
            "team_meeting",
            "sales_call",
            "client_check_in",
            "interview",
            "daily_standup",
            "one_on_one_meeting",
            "lecture",
            "code_review",
        ]
    ] = None
    """Defines the style of the summary, such as general, team meeting, or sales call."""

    text_format: Optional[Literal["plain_text", "markdown"]] = None
    """Determines the text format of the summary, such as plain text or markdown."""

    word_limit: Optional[int] = None
    """Sets the maximum number of words in the meeting summary."""


class DataAIConfigTranscription(BaseModel):
    """Transcription Configurations"""

    keywords: Optional[List[str]] = None
    """Adds specific terms to improve accurate detection during transcription."""

    language: Optional[Literal["en-US", "en-IN", "de", "hi", "sv", "ru", "pl", "el", "fr", "nl"]] = None
    """Specifies the language code for transcription to ensure accurate results.

    If omitted, the language is auto-detected for post-meeting (Whisper)
    transcription.
    """

    profanity_filter: Optional[bool] = None
    """Control the inclusion of offensive language in transcriptions."""


class DataAIConfig(BaseModel):
    """
    The AI Config allows you to customize the behavior of meeting transcriptions and summaries
    """

    summarization: Optional[DataAIConfigSummarization] = None
    """Summary Config"""

    transcription: Optional[DataAIConfigTranscription] = None
    """Transcription Configurations"""


class DataRecordingConfigAudioConfig(BaseModel):
    """Object containing configuration regarding the audio that is being recorded."""

    channel: Optional[Literal["mono", "stereo"]] = None
    """Audio signal pathway within an audio file that carries a specific sound source."""

    codec: Optional[Literal["MP3", "AAC"]] = None
    """Codec using which the recording will be encoded.

    If VP8/VP9 is selected for videoConfig, changing audioConfig is not allowed. In
    this case, the codec in the audioConfig is automatically set to vorbis.
    """

    export_file: Optional[bool] = None
    """Controls whether to export audio file seperately"""


class DataRecordingConfigLiveStreamingConfig(BaseModel):
    rtmp_url: Optional[str] = None
    """RTMP URL to stream to"""


class DataRecordingConfigRealtimekitBucketConfig(BaseModel):
    enabled: bool
    """Controls whether recordings are uploaded to RealtimeKit's bucket.

    If set to false, `download_url`, `audio_download_url`, `download_url_expiry`
    won't be generated for a recording.
    """


class DataRecordingConfigStorageConfigUnionMember0(BaseModel):
    account_id: Optional[str] = None
    """Cloudflare account ID, a 32-character hexadecimal string.

    Required for `cloudflare` storage.
    """

    auth_method: Optional[Literal["KEY", "PASSWORD"]] = None
    """Authentication method used for "sftp" type storage medium"""

    bucket: Optional[str] = None
    """Name of the storage medium's bucket."""

    host: Optional[str] = None
    """SSH destination server host for SFTP type storage medium"""

    path: Optional[str] = None
    """Path relative to the bucket root at which the recording will be placed."""

    port: Optional[float] = None
    """SSH destination server port for SFTP type storage medium"""

    region: Optional[str] = None
    """Region of the storage medium."""

    type: Optional[Literal["gcs"]] = None

    username: Optional[str] = None
    """SSH destination server username for SFTP type storage medium"""


class DataRecordingConfigStorageConfigUnionMember1(BaseModel):
    access_key: object

    region: object

    secret: object

    account_id: Optional[str] = None
    """Cloudflare account ID, a 32-character hexadecimal string.

    Required for `cloudflare` storage.
    """

    auth_method: Optional[Literal["KEY", "PASSWORD"]] = None
    """Authentication method used for "sftp" type storage medium"""

    bucket: Optional[str] = None
    """Name of the storage medium's bucket."""

    host: Optional[str] = None
    """SSH destination server host for SFTP type storage medium"""

    path: Optional[str] = None
    """Path relative to the bucket root at which the recording will be placed."""

    port: Optional[float] = None
    """SSH destination server port for SFTP type storage medium"""

    type: Optional[Literal["aws"]] = None

    username: Optional[str] = None
    """SSH destination server username for SFTP type storage medium"""


class DataRecordingConfigStorageConfigUnionMember2(BaseModel):
    access_key: object

    region: object

    account_id: Optional[str] = None
    """Cloudflare account ID, a 32-character hexadecimal string.

    Required for `cloudflare` storage.
    """

    auth_method: Optional[Literal["KEY", "PASSWORD"]] = None
    """Authentication method used for "sftp" type storage medium"""

    bucket: Optional[str] = None
    """Name of the storage medium's bucket."""

    host: Optional[str] = None
    """SSH destination server host for SFTP type storage medium"""

    path: Optional[str] = None
    """Path relative to the bucket root at which the recording will be placed."""

    port: Optional[float] = None
    """SSH destination server port for SFTP type storage medium"""

    type: Optional[Literal["azure", "digitalocean"]] = None

    username: Optional[str] = None
    """SSH destination server username for SFTP type storage medium"""


class DataRecordingConfigStorageConfigUnionMember3(BaseModel):
    account_id: Optional[str] = None
    """Cloudflare account ID, a 32-character hexadecimal string.

    Required for `cloudflare` storage.
    """

    auth_method: Optional[Literal["KEY"]] = None

    bucket: Optional[str] = None
    """Name of the storage medium's bucket."""

    host: Optional[str] = None
    """SSH destination server host for SFTP type storage medium"""

    path: Optional[str] = None
    """Path relative to the bucket root at which the recording will be placed."""

    port: Optional[float] = None
    """SSH destination server port for SFTP type storage medium"""

    region: Optional[str] = None
    """Region of the storage medium."""

    type: Optional[Literal["aws", "azure", "digitalocean", "gcs", "sftp", "cloudflare"]] = None
    """Type of storage media."""

    username: Optional[str] = None
    """SSH destination server username for SFTP type storage medium"""


class DataRecordingConfigStorageConfigUnionMember4(BaseModel):
    account_id: Optional[str] = None
    """Cloudflare account ID, a 32-character hexadecimal string.

    Required for `cloudflare` storage.
    """

    auth_method: Optional[Literal["PASSWORD"]] = None

    bucket: Optional[str] = None
    """Name of the storage medium's bucket."""

    host: Optional[str] = None
    """SSH destination server host for SFTP type storage medium"""

    path: Optional[str] = None
    """Path relative to the bucket root at which the recording will be placed."""

    port: Optional[float] = None
    """SSH destination server port for SFTP type storage medium"""

    region: Optional[str] = None
    """Region of the storage medium."""

    type: Optional[Literal["aws", "azure", "digitalocean", "gcs", "sftp", "cloudflare"]] = None
    """Type of storage media."""

    username: Optional[str] = None
    """SSH destination server username for SFTP type storage medium"""


class DataRecordingConfigStorageConfigUnionMember5(BaseModel):
    account_id: str
    """Cloudflare account ID, a 32-character hexadecimal string.

    Required for `cloudflare` storage.
    """

    auth_method: Optional[Literal["KEY", "PASSWORD"]] = None
    """Authentication method used for "sftp" type storage medium"""

    bucket: Optional[str] = None
    """Name of the storage medium's bucket."""

    host: Optional[str] = None
    """SSH destination server host for SFTP type storage medium"""

    path: Optional[str] = None
    """Path relative to the bucket root at which the recording will be placed."""

    port: Optional[float] = None
    """SSH destination server port for SFTP type storage medium"""

    region: Optional[str] = None
    """Region of the storage medium."""

    type: Optional[Literal["cloudflare"]] = None

    username: Optional[str] = None
    """SSH destination server username for SFTP type storage medium"""


DataRecordingConfigStorageConfig: TypeAlias = Union[
    DataRecordingConfigStorageConfigUnionMember0,
    DataRecordingConfigStorageConfigUnionMember1,
    DataRecordingConfigStorageConfigUnionMember2,
    DataRecordingConfigStorageConfigUnionMember3,
    DataRecordingConfigStorageConfigUnionMember4,
    DataRecordingConfigStorageConfigUnionMember5,
    None,
]


class DataRecordingConfigVideoConfigWatermarkSize(BaseModel):
    """Size of the watermark"""

    height: Optional[int] = None
    """Height of the watermark in px"""

    width: Optional[int] = None
    """Width of the watermark in px"""


class DataRecordingConfigVideoConfigWatermark(BaseModel):
    """Watermark to be added to the recording"""

    position: Optional[Literal["left top", "right top", "left bottom", "right bottom"]] = None
    """Position of the watermark"""

    size: Optional[DataRecordingConfigVideoConfigWatermarkSize] = None
    """Size of the watermark"""

    url: Optional[str] = None
    """URL of the watermark image"""


class DataRecordingConfigVideoConfig(BaseModel):
    codec: Optional[Literal["H264", "VP8", "VP9"]] = None
    """Codec using which the recording will be encoded."""

    export_file: Optional[bool] = None
    """Controls whether to export video file seperately"""

    height: Optional[int] = None
    """Height of the recording video in pixels"""

    watermark: Optional[DataRecordingConfigVideoConfigWatermark] = None
    """Watermark to be added to the recording"""

    width: Optional[int] = None
    """Width of the recording video in pixels"""


class DataRecordingConfig(BaseModel):
    """Recording Configurations to be used for this meeting.

    This level of configs takes higher preference over App level configs on the RealtimeKit developer portal.
    """

    audio_config: Optional[DataRecordingConfigAudioConfig] = None
    """Object containing configuration regarding the audio that is being recorded."""

    file_name_prefix: Optional[str] = None
    """Adds a prefix to the beginning of the file name of the recording."""

    live_streaming_config: Optional[DataRecordingConfigLiveStreamingConfig] = None

    max_seconds: Optional[float] = None
    """
    Specifies the maximum duration for recording in seconds, ranging from a minimum
    of 60 seconds to a maximum of 24 hours.
    """

    realtimekit_bucket_config: Optional[DataRecordingConfigRealtimekitBucketConfig] = None

    storage_config: Optional[DataRecordingConfigStorageConfig] = None

    video_config: Optional[DataRecordingConfigVideoConfig] = None


class DataSip(BaseModel):
    """SIP dial-in details. `null` if SIP is not enabled for the meeting."""

    password: str
    """Password for SIP digest authentication. Keep it secret."""

    sip_uri: str
    """SIP URI to dial. Configure it in your SIP provider or PBX."""

    username: str
    """Username for SIP digest authentication."""


class Data(BaseModel):
    """Data returned by the operation"""

    id: str
    """ID of the meeting."""

    created_at: datetime
    """Timestamp the object was created at. The time is returned in ISO format."""

    updated_at: datetime
    """Timestamp the object was updated at. The time is returned in ISO format."""

    ai_config: Optional[DataAIConfig] = None
    """
    The AI Config allows you to customize the behavior of meeting transcriptions and
    summaries
    """

    live_stream_on_start: Optional[bool] = None
    """Specifies if the meeting should start getting livestreamed on start."""

    persist_chat: Optional[bool] = None
    """Specifies if Chat within a meeting should persist for a week."""

    record_on_start: Optional[bool] = None
    """
    Specifies if the meeting should start getting recorded as soon as someone joins
    the meeting.
    """

    recording_config: Optional[DataRecordingConfig] = None
    """Recording Configurations to be used for this meeting.

    This level of configs takes higher preference over App level configs on the
    RealtimeKit developer portal.
    """

    session_keep_alive_time_in_secs: Optional[float] = None
    """
    Time in seconds, for which a session remains active, after the last participant
    has left the meeting.
    """

    sip: Optional[DataSip] = None
    """SIP dial-in details. `null` if SIP is not enabled for the meeting."""

    status: Optional[Literal["ACTIVE", "INACTIVE"]] = None
    """Whether the meeting is `ACTIVE` or `INACTIVE`.

    Users will not be able to join an `INACTIVE` meeting.
    """

    summarize_on_end: Optional[bool] = None
    """Automatically generate summary of meetings using transcripts.

    Requires Transcriptions to be enabled, and can be retrieved via Webhooks or
    summary API.
    """

    title: Optional[str] = None
    """Title of the meeting."""

    transcribe_on_end: Optional[bool] = None
    """Automatically generate transcripts when the meeting ends."""


class MeetingReplaceMeetingByIDResponse(BaseModel):
    success: bool
    """Success status of the operation"""

    data: Optional[Data] = None
    """Data returned by the operation"""
