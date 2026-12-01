# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from datetime import datetime
from typing_extensions import Literal, TypeAlias

from ..._models import BaseModel

__all__ = [
    "RecordingGetRecordingsResponse",
    "Data",
    "DataMeeting",
    "DataMeetingRecordingConfig",
    "DataMeetingRecordingConfigAudioConfig",
    "DataMeetingRecordingConfigLiveStreamingConfig",
    "DataMeetingRecordingConfigRealtimekitBucketConfig",
    "DataMeetingRecordingConfigStorageConfig",
    "DataMeetingRecordingConfigStorageConfigUnionMember0",
    "DataMeetingRecordingConfigStorageConfigUnionMember1",
    "DataMeetingRecordingConfigStorageConfigUnionMember2",
    "DataMeetingRecordingConfigStorageConfigUnionMember3",
    "DataMeetingRecordingConfigStorageConfigUnionMember4",
    "DataMeetingRecordingConfigStorageConfigUnionMember5",
    "DataMeetingRecordingConfigVideoConfig",
    "DataMeetingRecordingConfigVideoConfigWatermark",
    "DataMeetingRecordingConfigVideoConfigWatermarkSize",
    "DataMeetingSip",
    "DataStorageConfig",
    "DataStorageConfigUnionMember0",
    "DataStorageConfigUnionMember1",
    "DataStorageConfigUnionMember2",
    "DataStorageConfigUnionMember3",
    "DataStorageConfigUnionMember4",
    "DataStorageConfigUnionMember5",
    "Paging",
]


class DataMeetingRecordingConfigAudioConfig(BaseModel):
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


class DataMeetingRecordingConfigLiveStreamingConfig(BaseModel):
    rtmp_url: Optional[str] = None
    """RTMP URL to stream to"""


class DataMeetingRecordingConfigRealtimekitBucketConfig(BaseModel):
    enabled: bool
    """Controls whether recordings are uploaded to RealtimeKit's bucket.

    If set to false, `download_url`, `audio_download_url`, `download_url_expiry`
    won't be generated for a recording.
    """


class DataMeetingRecordingConfigStorageConfigUnionMember0(BaseModel):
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


class DataMeetingRecordingConfigStorageConfigUnionMember1(BaseModel):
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


class DataMeetingRecordingConfigStorageConfigUnionMember2(BaseModel):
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


class DataMeetingRecordingConfigStorageConfigUnionMember3(BaseModel):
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


class DataMeetingRecordingConfigStorageConfigUnionMember4(BaseModel):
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


class DataMeetingRecordingConfigStorageConfigUnionMember5(BaseModel):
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


DataMeetingRecordingConfigStorageConfig: TypeAlias = Union[
    DataMeetingRecordingConfigStorageConfigUnionMember0,
    DataMeetingRecordingConfigStorageConfigUnionMember1,
    DataMeetingRecordingConfigStorageConfigUnionMember2,
    DataMeetingRecordingConfigStorageConfigUnionMember3,
    DataMeetingRecordingConfigStorageConfigUnionMember4,
    DataMeetingRecordingConfigStorageConfigUnionMember5,
    None,
]


class DataMeetingRecordingConfigVideoConfigWatermarkSize(BaseModel):
    """Size of the watermark"""

    height: Optional[int] = None
    """Height of the watermark in px"""

    width: Optional[int] = None
    """Width of the watermark in px"""


class DataMeetingRecordingConfigVideoConfigWatermark(BaseModel):
    """Watermark to be added to the recording"""

    position: Optional[Literal["left top", "right top", "left bottom", "right bottom"]] = None
    """Position of the watermark"""

    size: Optional[DataMeetingRecordingConfigVideoConfigWatermarkSize] = None
    """Size of the watermark"""

    url: Optional[str] = None
    """URL of the watermark image"""


class DataMeetingRecordingConfigVideoConfig(BaseModel):
    codec: Optional[Literal["H264", "VP8", "VP9"]] = None
    """Codec using which the recording will be encoded."""

    export_file: Optional[bool] = None
    """Controls whether to export video file seperately"""

    height: Optional[int] = None
    """Height of the recording video in pixels"""

    watermark: Optional[DataMeetingRecordingConfigVideoConfigWatermark] = None
    """Watermark to be added to the recording"""

    width: Optional[int] = None
    """Width of the recording video in pixels"""


class DataMeetingRecordingConfig(BaseModel):
    """Recording Configurations to be used for this meeting.

    This level of configs takes higher preference over App level configs on the RealtimeKit developer portal.
    """

    audio_config: Optional[DataMeetingRecordingConfigAudioConfig] = None
    """Object containing configuration regarding the audio that is being recorded."""

    file_name_prefix: Optional[str] = None
    """Adds a prefix to the beginning of the file name of the recording."""

    live_streaming_config: Optional[DataMeetingRecordingConfigLiveStreamingConfig] = None

    max_seconds: Optional[float] = None
    """
    Specifies the maximum duration for recording in seconds, ranging from a minimum
    of 60 seconds to a maximum of 24 hours.
    """

    realtimekit_bucket_config: Optional[DataMeetingRecordingConfigRealtimekitBucketConfig] = None

    storage_config: Optional[DataMeetingRecordingConfigStorageConfig] = None

    video_config: Optional[DataMeetingRecordingConfigVideoConfig] = None


class DataMeetingSip(BaseModel):
    """SIP dial-in details. `null` if SIP is not enabled for the meeting."""

    password: str
    """Password for SIP digest authentication. Keep it secret."""

    sip_uri: str
    """SIP URI to dial. Configure it in your SIP provider or PBX."""

    username: str
    """Username for SIP digest authentication."""


class DataMeeting(BaseModel):
    id: str
    """ID of the meeting."""

    created_at: datetime
    """Timestamp the object was created at. The time is returned in ISO format."""

    updated_at: datetime
    """Timestamp the object was updated at. The time is returned in ISO format."""

    live_stream_on_start: Optional[bool] = None
    """Specifies if the meeting should start getting livestreamed on start."""

    persist_chat: Optional[bool] = None
    """Specifies if Chat within a meeting should persist for a week."""

    record_on_start: Optional[bool] = None
    """
    Specifies if the meeting should start getting recorded as soon as someone joins
    the meeting.
    """

    recording_config: Optional[DataMeetingRecordingConfig] = None
    """Recording Configurations to be used for this meeting.

    This level of configs takes higher preference over App level configs on the
    RealtimeKit developer portal.
    """

    session_keep_alive_time_in_secs: Optional[float] = None
    """
    Time in seconds, for which a session remains active, after the last participant
    has left the meeting.
    """

    sip: Optional[DataMeetingSip] = None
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


class DataStorageConfigUnionMember0(BaseModel):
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


class DataStorageConfigUnionMember1(BaseModel):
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


class DataStorageConfigUnionMember2(BaseModel):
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


class DataStorageConfigUnionMember3(BaseModel):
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


class DataStorageConfigUnionMember4(BaseModel):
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


class DataStorageConfigUnionMember5(BaseModel):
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


DataStorageConfig: TypeAlias = Union[
    DataStorageConfigUnionMember0,
    DataStorageConfigUnionMember1,
    DataStorageConfigUnionMember2,
    DataStorageConfigUnionMember3,
    DataStorageConfigUnionMember4,
    DataStorageConfigUnionMember5,
    None,
]


class Data(BaseModel):
    id: str
    """ID of the recording"""

    audio_download_url: Optional[str] = None
    """
    If the audio_config is passed, the URL for downloading the audio recording is
    returned.
    """

    download_url: Optional[str] = None
    """URL where the recording can be downloaded."""

    download_url_expiry: Optional[datetime] = None
    """Timestamp when the download URL expires."""

    file_size: Optional[float] = None
    """File size of the recording, in bytes."""

    invoked_time: datetime
    """Timestamp when this recording was invoked."""

    output_file_name: str
    """File name of the recording."""

    session_id: Optional[str] = None
    """ID of the meeting session this recording is for."""

    started_time: Optional[datetime] = None
    """Timestamp when this recording actually started after being invoked.

    Usually a few seconds after `invoked_time`.
    """

    status: Literal["INVOKED", "RECORDING", "UPLOADING", "UPLOADED", "ERRORED", "PAUSED"]
    """Current status of the recording."""

    stopped_time: Optional[datetime] = None
    """Timestamp when this recording was stopped.

    Optional; is present only when the recording has actually been stopped.
    """

    meeting: Optional[DataMeeting] = None

    recording_duration: Optional[int] = None
    """Total recording time in seconds."""

    storage_config: Optional[DataStorageConfig] = None


class Paging(BaseModel):
    end_offset: float

    start_offset: float

    total_count: float


class RecordingGetRecordingsResponse(BaseModel):
    data: List[Data]

    paging: Paging

    success: bool
