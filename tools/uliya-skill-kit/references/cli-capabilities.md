# Uliya NAS CLI Public Capability Catalog

> This document is generated automatically from the public capability catalog. Do not edit it by hand. Use `data/capability-catalog.json` as the source of truth for exact CLI, Action, parameter, effect, approval, and completion fields.

- Catalog version: 2.2.0
- Generated on: 2026-11-05
- Public CLIs: 9
- Public Actions: 84

## How to use this catalog

1. Start from "Find a capability by need" to confirm which capability domain the need belongs to.
2. For a simple task, pick one CLI/Action; for multi-step tasks, refer to "Common combination scenarios".
3. Open the "Technical reference" to verify parameters, effects, approval, return results, and completion evidence.
4. Use only capabilities that exist in the catalog. When no capability matches, state that explicitly; never guess or invent.

### Glossary
- **Capability domain**: A group of NAS capabilities with related purposes, such as file management, albums, or surveillance.
- **CLI capability**: A public entry point for a capability group, such as ug-filesystem; developers normally select a CLI from the requested outcome.
- **Action**: A specific operation exposed by a CLI, such as find for locating files.
- **Effect**: Whether an operation only reads data or can move, delete, create, or modify data.
- **Approval**: Whether the user or workflow must confirm an operation before a risky effect is executed.

## Find a capability by need

| Capability domain | Typical requests | Capability boundaries | Available CLIs |
| --- | --- | --- | --- |
| File management | Find files or browse folders; organize the Downloads folder; find duplicates, apply tags, move files, or delete files | Write operations such as delete and move must follow approval requirements; when nothing is found, do not widen the scope automatically and do not substitute similar files | `ug-filesystem`, `ug-filemgr`, `file-workflow` |
| Albums | Find photos by person, location, time, or visual content; create an album; organize photos into a timeline | Confirm the selected real photos before creating or modifying an album; never invent photo IDs, album IDs, or file paths | `ug-photo` |
| Surveillance | Query surveillance events for a time period; identify the people or vehicles in the footage; collect evidence for selected events | Report only real returned events and identity results; follow the permission and approval requirements when faces, license plates, or other sensitive information is involved | `ug-surveillance` |
| Media | Find movies or TV shows; control video playback; search for or download subtitles | Obtain a real video and subtitle result before downloading subtitles; when nothing matches, return an honest empty result | `ug-video` |
| Music | Find music by song, artist, album, or genre; play, pause, skip tracks, or adjust the volume | Keep the user's filter conditions before playing a specified result; when the search result is empty, do not automatically play other music instead | `ug-music` |
| Documents | Read or extract document content; document Q&A, translation, drafting, or reconciliation | Obtain the real document first, then process its content; never treat content from a document that was not read as fact | `ug-document` |
| Knowledge | Query official knowledge; collect material; transcribe recordings into text and save them | Answers and material must come from real retrieval results; make the content and destination clear before saving | `ug-knowledge` |

## Common combination scenarios

### Organize the Downloads folder

- Typical request: Help me find the duplicate files in my Downloads folder; after I confirm, organize the files to keep into the archive folder.

**Required capabilities**

1. `ug-filesystem/ls`: Read the real files in the Downloads folder
2. `ug-filemgr/scan-dedupe`: Scan and generate duplicate-file candidates
3. `file-workflow/batch-move`: Batch-move the selected files after the user confirms

- Capability boundary: Show the scan results first; confirmation is required before moving or deleting, and files must never be deleted silently.

### Create a travel album

- Typical request: Find the seaside and kids photos from last year and turn them into a travel album

**Required capabilities**

1. `ug-photo/search-picture`: Find photos by time, location, person, and visual-content conditions
2. `ug-photo/create-album`: Create the album from the real photos the user confirmed

- Capability boundary: Stop creating when the search is empty; do not invent photos or add similar-theme photos to the album automatically.

### Review overnight surveillance events

- Typical request: Were there any anomalies in the garage this week? Who was it? Organize the evidence into a written summary

**Required capabilities**

1. `ug-surveillance/event-timeline`: Query this week's real garage surveillance events
2. `ug-surveillance/identity-resolve`: Resolve identities for the people or vehicles in the events
3. `ug-surveillance/event-evidence`: Collect evidence and supporting material for the selected events

- Capability boundary: When an identity is uncertain, it must be explicitly marked unknown; never complete the conclusion with similar people or events from other time ranges.

### Find a science-fiction movie and subtitles

- Typical request: Find a science-fiction movie from the last few years and check whether Chinese subtitles are available.

**Required capabilities**

1. `ug-video/search`: Filter real media results by genre and release period
2. `ug-video/subtitle-search`: Search for subtitles for the video selected by the user

- Capability boundary: When subtitles must be downloaded, use subtitle-download based on a real subtitle file-id; never skip the search and invent an ID directly.

### Search for music and adjust the volume

- Typical request: Play Jay Chou's Rice Field and set the volume to 30%.

**Required capabilities**

1. `ug-music/search`: Search and play music by artist and title (with --play)
2. `ug-music/control`: Set the current player volume to the value requested by the user

- Capability boundary: Do not play a different song when the requested song cannot be found; control results must follow the real player return.

### Archive contracts and invoices

- Typical request: Find this year's contracts and invoices, tag them by project, and organize them in an archive folder.

**Required capabilities**

1. `ug-filesystem/find`: Find files matching the year and file-type conditions
2. `ug-document/extract`: Extract project and other archiving evidence from the real documents
3. `ug-filemgr/tag-add-file`: Apply project tags to the files confirmed by the user
4. `ug-filesystem/mkdir`: Create an explicit archive folder
5. `ug-filesystem/cpmv`: Copy or move the files into the archive folder after confirmation

- Capability boundary: Do not guess project ownership when document content extraction fails; confirm the scope before moving or overwriting.

### Transcribe and archive meeting audio

- Typical request: Transcribe today's meeting recording and save it as meeting notes.

**Required capabilities**

1. `ug-knowledge/audio-transcription`: Transcribe the real recording into text
2. `ug-knowledge/save-text`: Save the user-confirmed transcript as text

- Capability boundary: If transcription fails or the content is incomplete, say so first and never invent the missing content; confirm the destination before saving.

## Technical reference

### Invocation

~~~text
cli.invoke --cli <CLI> --action <ACTION> -- <ACTION_OPTIONS>
~~~

Successful results use ok=true and data; failed results use ok=false and a structured error.

Sample output is synthetic and shows only the shape of the data field; it is not a real-device response. Treat the fields and values returned by the target environment as authoritative.

### Capability domain overview

| Capability domain | Name | Description | CLI count |
| --- | --- | --- | ---: |
| music | Music | Search for music and control music playback. | 1 |
| media | Media | Search media libraries, control playback, and manage subtitles. | 1 |
| monitor | Surveillance | Query cameras, surveillance events, identities, and evidence. | 1 |
| file | File management | Browse, search, modify, and organize NAS files. | 3 |
| document | Documents | Read, query, extract, translate, reconcile, and draft documents. | 1 |
| knowledge | Knowledge | Query official knowledge, collect evidence, transcribe audio, and save text. | 1 |
| album | Albums | Search photos and albums, and create or organize albums. | 1 |

### Music (music)

#### ug-music

Search for music and control the music player.

- full profile responsible sub-expert: `media-agent`

##### control

Control the current music player: pause, resume, skip, seek, volume, speed, mode, and stop timer

- Parameters: operation*, string, values=pause|resume|stop|next|previous|seek|set-volume|volume-up|volume-down|set-speed|set-playback-mode|set-stop-timer, Control operation: pause, resume, stop, next, previous, seek, set-volume, volume-up, volume-down, set-speed, set-playback-mode, or set-stop-timer.; percent, integer, min=0, max=100, Volume percentage, integer 0-100. Meaning depends on operation: for set-volume it is the target volume ("set to 60%" -> 60); for volume-up/volume-down it is the change in percentage points relative to the current volume ("turn down 10%" -> 10), range (0, 100].; playback-mode, string, values=sequential|loop_single|shuffle, Playback mode: sequential, loop_single, or shuffle. Use only with operation=set-playback-mode.; position-ms, integer, min=-9007199254740991, max=9007199254740991, Position or offset in milliseconds; use a negative number to rewind relatively. Use only with operation=seek.; seek-type, string, values=abs|absolute|rel|relative, Seek mode: abs/absolute for an absolute position, rel/relative for an offset. Use only with operation=seek.; speed, number, max=2, Playback speed in the range (0, 2]. Use only with operation=set-speed. Schema constraints: {"exclusiveMinimum":0}.; stop-after-minutes, integer, min=0, max=9007199254740991, Stop playback after this many minutes; 0 clears the timer. Use only with operation=set-stop-timer.
- Effect: state-change
- Approval: none
- Return highlights: The requested control operation and its real success or failure state
- Permissions: unknown
- Prerequisites: unknown
- Error codes: unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Invocation example:

~~~text
cli.invoke --cli ug-music --action control -- --operation set-volume --percent 80
~~~

Sample output (synthetic illustration, not a real-device response):

~~~json
{
  "command_id": "cmd-music-001",
  "action": "set-volume",
  "params": {
    "volume": 80
  },
  "status": "success"
}
~~~

##### search

Search, browse, or play music resources; use type to choose the resource type and set play to start playback immediately.

- Parameters: album-name, string, Exact-search filter - album name, e.g. "Fantasy"; typically used with search-type=exact-song. Schema constraints: {"minLength":1}.; end-year, integer, min=0, max=9007199254740991, Ending release year for type=year; 0 means unrestricted.; keyword, string, Search or playback keyword; provide a song, artist, album, genre, or playlist name for the selected type. Omit when browsing albums, genres, years, playlists, the library, favorites, or recent plays. Schema constraints: {"minLength":1}.; limit, integer, min=1, max=50, How many songs to recommend in this batch, 1-50. Fill it in only when the user gave a number ("recommend 5 songs" -> 5); "a few" or "some" is not a number, so omit it rather than guessing; song searches, an artist's songs, random, genre and taste-based recommendations all default to 20 when omitted. Not accepted with play.; offset, integer, min=0, max=9007199254740991, For "show me another batch", fill in next_offset from the previous batch's reply facts and keep every other argument unchanged; no next_offset means there is nothing more to recommend. Not accepted with play.; page, integer, min=1, max=9007199254740991, Low-frequency list page, 1-based; usually omit to get page 1.; page-size, integer, min=1, max=50, Items per page, 1-50; library browse defaults to 50 when omitted.; personalized, boolean, Set to true only when the user makes their own history the filter ("based on my preferences", "the kind in my favorites", "what I usually listen to"): it starts from favorites, drops what was just played and tops up from their most-played artists. Only valid with type=collection. The basis is favorites and artists - the library carries no genre data, so never present the result as a genre pick. With `--play` it plays the first match instead of returning a list; the filtering itself is identical.; play, boolean, Start playback directly; omit or false to return candidates/list only. When true, the action invokes the matching play action.; playback-mode, string, values=sequential|loop_single|shuffle, Playback mode to set in the same request: sequential (list loop), loop_single, or shuffle. Use control set-playback-mode when changing only the mode.; playindex, integer, min=0, max=49, Zero-based index of the queue item to start from; omit to start at the beginning.; singer-name, string, Exact-search filter - artist name, e.g. "Jay Chou"; typically used with search-type=exact-song. Schema constraints: {"minLength":1}.; songlist-id, integer, min=1, max=9007199254740991, Real playlist id for playlist details or playback by id; never invent it.; start-year, integer, min=0, max=9007199254740991, Starting release year for type=year; 0 means unrestricted.; type*, string, values=query|song|singer|album|genre|year|songlist|library|collection|recent|random, Resource type: query for a general query, song, singer, album, genre, year, songlist, library, collection (the favorites list itself), recent (the recently played list itself), or random.
- Effect: read
- Approval: none
- Return highlights: Music candidates or the playback result; with play, returns the started item, and list results keep real IDs for follow-up actions.
- Permissions: unknown
- Prerequisites: unknown
- Error codes: unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Invocation example:

~~~text
cli.invoke --cli ug-music --action search -- --type song --keyword "Jay Chou Rice Field"
~~~

Sample output (synthetic illustration, not a real-device response):

~~~json
{
  "keyword": "Sunny Day",
  "items": [
    {
      "id": "song_1001",
      "title": "Sunny Day",
      "resource_type": "audio",
      "cover": "/nas/music/covers/1001.jpg",
      "subtitle": "Ye Huimei - Jay Chou",
      "play_type": "audio",
      "audio_id": "audio_1001",
      "audio_path": "/nas/music/Jay Chou/Sunny Day.mp3",
      "year": "2003"
    }
  ],
  "length": 1,
  "total": 1
}
~~~

### Media (media)

#### ug-video

Search for videos, control playback, and manage subtitles.

- full profile responsible sub-expert: `media-agent`

##### control

Control the current video player, including pause, continue, previous, and next

- Parameters: operation*, string, values=pause|continue|next|previous, Control operation: pause=pause, continue=continue, next=next episode, previous=previous episode.
- Effect: state-change
- Approval: none
- Return highlights: The requested playback control operation and its real state
- Permissions: unknown
- Prerequisites: unknown
- Error codes: unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Invocation example:

~~~text
cli.invoke --cli ug-video --action control -- --operation pause
~~~

Sample output (synthetic illustration, not a real-device response):

~~~json
{
  "command_id": "cmd-video-001",
  "action": "pause",
  "status": "success"
}
~~~

##### search

Search, browse, filter, or play videos; use type to choose the resource type and set play to start playback immediately.

- Parameters: actor-keyword, string, repeatable, Director or credited creator names supplied by the user, filled in verbatim (e.g. "Hayao Miyazaki", "Stephen Chow"). Repeat the whole flag for multiple names. The remote side has no person-filter parameter, so both library and updated check the directors and actors fields of each candidate locally; updated checks only within the recently updated list, and you must not switch to library to search the whole library. Do not replace this with a keyword search or type=actor, and do not drop this condition and keep recommending when there are no hits. Schema constraints: {"items.minLength":1,"minItems":1,"maxItems":4}.; all-limit, integer, min=0, max=100, Video-library candidate count in the activity aggregate, from 0 to 100; at least one of the three activity limits must be greater than 0.; classification, string, values=all|movie|tv|other, Video classification: all/movie/tv/other; library browsing accepts all values, library+play and ordinary random playback require movie or tv, and regional random playback must omit it.; collection-id, string, Real collection id from a search or list candidate; use for playback by collection id. Schema constraints: {"minLength":1}.; country-keyword, string, The region name the user said out loud, filled in verbatim ("Japan", "USA", "Mainland China", "Hong Kong", "South Korea"). Region search uses global text retrieval: it matches the library by words in titles and synopses, so it neither needs nor accepts numeric IDs. **Full region names work better than abbreviations**: real-device testing with Chinese region names returned matches for full names but nothing for colloquial abbreviations - so first expand the user's abbreviation into a full region name, in the language the library content uses, before filling it in. library, region, release-date, random, and updated all accept it. updated checks only against titles and synopses in the recently updated list, without whole-library text retrieval; the same applies with play: filter by the conditions first, then play the first match. Schema constraints: {"minLength":1}.; create-time-order, boolean, Whether to sort by creation time; use only for non-playback lists of type=favorites, recent, or updated.; episode, integer, min=0, max=9007199254740991, Episode number; 0 means unspecified and explicit episodes start at 1. Fill it in only when the user names an episode explicitly.; favorites-limit, integer, min=0, max=100, Favorite candidate count in the activity aggregate, from 0 to 100; at least one of the three activity limits must be greater than 0.; identify-status, integer, min=0, max=9007199254740991, Library identification-status filter number; use only with type=library and omit when unsure.; keyword, string, Search or playback keyword; for type=query/media/actor/collection provide a title, actor name, or collection name. Do not use keyword with type=style - list styles first, then pass a real ug-style-id. Schema constraints: {"minLength":1}.; limit, integer, min=1, max=100, Search or filter candidate limit, range 1-100; normally omit.; media-lib-id, integer, min=0, max=9007199254740991, Media library id; only for type=recent, updated, or play media/collection. Use type=recent for a library's playback records, not library or activity.; offset, integer, min=0, max=9007199254740991, Starting position, 0-based. Use it to page non-playback query, media, actor, and collection keyword searches; when browsing the library by genre, region, or taste, fill in next_offset from the previous batch's reply facts for "show me another batch".; order-type, number, values=1|2, Sort direction: 1=ascending, 2=descending; omit when unsure.; page, integer, min=1, max=9007199254740991, List page number, starting at 1; normally omit to get page 1.; page-size, integer, min=1, max=9007199254740991, List items per page, at least 1; normally omit.; personalized, boolean, Set to true only when the user makes their own history the filter ("based on my preferences", "the kind in my favorites", "what I usually watch"): it reads favorites and recently watched items, derives the genre from them when none is specified, and subtracts what was already watched. **"Recommend a few..." and "let me see" alone do NOT count as grounds** - "recommend some American series for me to watch" only asks for American series, so browse normally by classification and region without setting it true. It is a filter, on the same level as classification, region, and year, and can be stacked with them. With `--play` it plays the first match instead of returning a list; the filtering itself is identical.; play, boolean, Whether to start playback; omit or false to return candidates/list, true invokes the matching play action.; recently-limit, integer, min=0, max=100, Recently-updated candidate count in the activity aggregate, from 0 to 100; at least one of the three activity limits must be greater than 0.; release-end, integer, min=-1, max=9007199254740991, Release end year; with type=release-date, provide at least one of release-start and release-end, and it can also be stacked on library, region, or updated browsing without play as a year filter.; release-start, integer, min=-1, max=9007199254740991, Release start year; with type=release-date, provide at least one of release-end and release-start, and it can also be stacked on library, region, or updated browsing without play as a year filter.; sort-type, integer, min=1, max=9007199254740991, Server sort-field number; omit when unsure.; style-keyword, string, repeatable, Genre words named by the user, filled in verbatim ("Animation", "Mystery", "Comedy"). Repeat the whole flag for multiple genres: `--style-keyword Comedy --style-keyword Romance`; the result is the union of both genres, with titles matching both ranked first. When omitted, recommendations follow the genres the user watches most. Do not fill in subjective descriptions such as "pleasant art style" or "good for watching at night"; those cannot be filtered. Both library and updated accept it: updated filters only within the recently updated list, and you must not switch to library to search the whole library. Schema constraints: {"items.minLength":1,"minItems":1,"maxItems":4}.; type*, string, values=query|media|collection|actor|style|library|favorites|recent|updated|region|release-date|activity|random, Resource type; prefer the most specific type and use query only when nothing else fits: query for a general title or natural-language search, media for title search or locating/playing a real video ID, collection for a collection name or real collection ID, actor for actor search or playback, style for listing styles or real ug-style-id collections, library for browsing the library (with play, plays a random movie or series), favorites for the favorites list itself, recent for the recently played list itself, updated for recent updates, region for region filtering, release-date for release-year filtering, activity for user activity aggregation, or random for random playback.; ug-style-id, integer, repeatable, min=1, max=9007199254740991, Real video style id, from the candidates returned by type=style without an id. Repeat the whole flag for multiple styles: `--ug-style-id 35 --ug-style-id 10749` (comedy and romance); the result is the union of both styles, with titles matching both ranked first. Multiple styles are supported only by type=library/region/release-date/updated browsing. Schema constraints: {"minItems":1,"maxItems":4}.; ug-video-info-id, integer, min=1, max=9007199254740991, Real video info id, must come from a search or list candidate; use with type=media.; ug-video-info-ids, string, Comma-separated string of video info ids; use for library filtering only when the ids are already known. Schema constraints: {"minLength":1}.; video-ids, string, Comma-separated string of video ids; with type=recent, use it to batch-query playback progress. Schema constraints: {"minLength":1}.; video-type, string, values=all|movie|tv|collection, Favorite type: all/movie/tv/collection; use only with type=favorites.; watch-status, integer, min=-1, max=9007199254740991, Library watch-status filter number; -1 means no restriction and the other numbers are defined by the server. Omit this field when you do not know the exact number; never use -1 to mean "not watched yet".; with-all, boolean, Whether a batch recent-play query includes all matching records.
- Effect: read
- Approval: none
- Return highlights: Video candidates or the playback result; with play, returns the started item, and candidates keep the real IDs needed for precise follow-up actions.
- Permissions: unknown
- Prerequisites: unknown
- Error codes: unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Invocation example:

~~~text
cli.invoke --cli ug-video --action search -- --type media --keyword "The Wandering Earth"
~~~

Sample output (synthetic illustration, not a real-device response):

~~~json
{
  "kind": "video_ai_search",
  "keyword": "animated movie",
  "count": 1,
  "page": {
    "total": 1,
    "is_last_page": true
  },
  "items": [
    {
      "id": "video_2001",
      "title": "Forest Journey",
      "resource_type": "media",
      "ug_video_info_id": 2001,
      "year": 2024,
      "rating": 8.6,
      "path": "/nas/video/forest-journey.mkv",
      "type": 1,
      "style_names": [
        "Animation",
        "Family"
      ],
      "directors": [
        "Li Ming"
      ],
      "actors": [
        "Wang Fang"
      ],
      "regions": [
        1
      ]
    }
  ]
}
~~~

##### shortlist

Look up several named titles at once and build a shortlist in the given order, recording hits and misses per title; does not start playback

- Parameters: title*, string, repeatable, Title to look up; repeatable. The shortlist keeps the order given, up to 12 titles. Schema constraints: {"items.minLength":1,"minItems":1,"maxItems":12}.
- Effect: read
- Approval: none
- Return highlights: An ordered shortlist with a per-title ledger of hits and misses.
- Permissions: unknown
- Prerequisites: unknown
- Error codes: unknown
- Stability: unknown
- Completion evidence: Verify the actual business result; a request ID, pending approval, or partial result is not full completion.

Invocation example:

~~~text
cli.invoke --cli ug-video --action shortlist -- --title "Example movie"
~~~

Sample output (synthetic illustration, not a real-device response):

~~~json
{
  "items": [
    {
      "id": "video_2001",
      "title": "Forest Journey",
      "status": "available",
      "path": "/nas/video/forest-journey.mkv"
    }
  ],
  "missing": [
    {
      "title": "Unavailable Title",
      "reason": "Not found in the media library"
    }
  ],
  "total": 2
}
~~~

##### subtitle-download

Download subtitle from candidate returned by subtitle-search

- Parameters: file-id*, integer, min=1, max=9007199254740991, Candidate subtitle file-id; must come from a subtitle-search result.; video-path*, string, Video file path for the chosen candidate; usually the video-path used by subtitle-search. Schema constraints: {"minLength":1}.
- Effect: state-change
- Approval: gateway
- Return highlights: The `status` and the download result; installation may be claimed only when completion is explicit
- Permissions: unknown
- Prerequisites: unknown
- Error codes: unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Invocation example:

~~~text
cli.invoke --cli ug-video --action subtitle-download -- --video-path "/nas/video/movie.mkv" --file-id 123
~~~

Sample output (synthetic illustration, not a real-device response):

~~~json
{
  "kind": "video_subtitle_download",
  "status": 0,
  "status_label": "Completed",
  "file_path": "/nas/video/forest-journey.zh-CN.srt"
}
~~~

##### subtitle-search

Search online subtitle candidates for a video

- Parameters: episode-number, integer, default=0, min=0, max=9007199254740991, Episode number; 0 means unspecified.; query, string, Full film or series title, without the subtitle language (e.g. "Spirited Away"). Without video-path, the action uses this title to find the local source in the library. Schema constraints: {"minLength":1}.; season-number, integer, default=0, min=0, max=9007199254740991, Season number; 0 means unspecified.; video-path, string, Absolute path of the source video file; optional: with only a film title in query, the action looks up the local source in the library by title (several sources trigger a choice card for the user). Fill it in only when you already hold a real path (given by the user, or a path from a previous result); never assemble one from a title, media ID, or sample path. Schema constraints: {"minLength":1}.
- Effect: read
- Approval: none
- Return highlights: Subtitle candidates, `file-id` values, languages, and match information
- Permissions: unknown
- Prerequisites: unknown
- Error codes: unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Invocation example:

~~~text
cli.invoke --cli ug-video --action subtitle-search -- --video-path "/nas/video/movie.mkv" --query "Chinese subtitles"
~~~

Sample output (synthetic illustration, not a real-device response):

~~~json
{
  "kind": "video_subtitle_search",
  "count": 1,
  "subtitles": [
    {
      "file_id": 31001,
      "subtitle_id": "sub_9001",
      "language": "zh-CN",
      "file_name": "forest-journey.zh-CN.srt",
      "status_label": "Downloadable",
      "download_count": 128
    }
  ]
}
~~~

### Surveillance (monitor)

#### ug-surveillance

Query surveillance devices, events, identities, and evidence.

- full profile responsible sub-expert: `security-monitor-agent`

##### cameras

Query camera list; first choice for camera candidates

- Parameters: include-deleted, boolean, default=false, Whether to include soft-deleted cameras.; status, integer, default=1, min=0, max=3, Camera status filter: 0 all, 1 added and not deleted, 2 soft-deleted only, 3 added and soft-deleted.
- Effect: read
- Approval: none
- Return highlights: Real `camera_id`/`device_id` values, locations, and status
- Permissions: unknown
- Prerequisites: unknown
- Error codes: unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Invocation example:

~~~text
cli.invoke --cli ug-surveillance --action cameras -- --status 1
~~~

Sample output (synthetic illustration, not a real-device response):

~~~json
{
  "items": [
    {
      "camera_id": "camera_01",
      "device_id": "device_01",
      "name": "Front Door Camera",
      "location": "First Floor Entrance",
      "status": "online"
    }
  ],
  "total": 1
}
~~~

##### event-evidence

Query events by time and conditions and obtain snapshots, clips, or playback evidence Without event-id, a time range is required.

- Parameters: camera-id, string, repeatable, Camera id; multiple values allowed per business CLI convention. Schema constraints: {"items.minLength":1}.; device-id, string, Device id; must come from cameras candidates or be explicitly provided by the user. Schema constraints: {"minLength":1}.; end-time, string, Query end time; use a specific time including the date. Schema constraints: {"minLength":1}.; event-id, string, repeatable, Event id; multiple values allowed per business CLI convention. Schema constraints: {"items.minLength":1,"minItems":1}.; evidence-type, string, repeatable, values=snapshot|clip|playback_position, Evidence type filter; common values snapshot, clip, playback_position.; floor, string, repeatable, Smart-home floor; repeatable and combined with room into a floor-room location. Schema constraints: {"items.minLength":1}.; identity-type, string, values=all|known|stranger, Face identity filter: all/known/stranger; only applies to AI face events (pair with HumanFace topic and ai source); non-face events will not match.; limit, integer, default=10, min=0, max=9007199254740991, Maximum number of events to return; the business CLI defaults to 10, and 0 means no limit.; location, string, repeatable, Location filter; fuzzy-matches device location tags or device names and expands to cameras; repeatable. Schema constraints: {"items.minLength":1}.; max-items, integer, default=5, min=1, max=9007199254740991, Maximum number of evidence items to return; the business CLI defaults to 5.; person-name, string, Filter by registered person name; only matches labeled faces; the server resolves it to face ids before filtering, and returns empty with a warning when no match. Schema constraints: {"minLength":1}.; purpose, string, values=agent_answer|user_review|export_request, default="agent_answer", Evidence purpose: agent_answer, user_review, export_request.; request-id, string, Caller request ID; used to correlate audit logs. Schema constraints: {"minLength":1}.; room, string, repeatable, Smart-home room; repeatable and combined with floor into a floor-room location. Schema constraints: {"items.minLength":1}.; start-time, string, Query start time; use a specific time including the date. Schema constraints: {"minLength":1}.; timezone, string, Timezone for the time range, e.g. Asia/Shanghai. Schema constraints: {"minLength":1}.; topic, string, repeatable, values=Human|HumanFace|Vehicle|Pet|Package, Event topic filter; common values Human, HumanFace, Vehicle, Pet, Package. Multiple values are OR-matched (repeat the flag).; ttl-sec, integer, min=1, max=9007199254740991, Validity in seconds for temporary evidence resources.
- Effect: read
- Approval: none
- Return highlights: Event snapshots or recordings and other evidence with their coverage; missing evidence is not complete coverage.
- Permissions: unknown
- Prerequisites: unknown
- Error codes: unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Invocation example:

~~~text
cli.invoke --cli ug-surveillance --action event-evidence -- --event-id "evt_123" --evidence-type snapshot
~~~

Sample output (synthetic illustration, not a real-device response):

~~~json
{
  "event_id": "event_1001",
  "items": [
    {
      "type": "image",
      "path": "/nas/surveillance/events/1001.jpg",
      "start_time": 1793404800000,
      "end_time": 1793404860000
    }
  ],
  "coverage": {
    "complete": true,
    "from": 1793404800000,
    "to": 1793404860000
  }
}
~~~

##### event-group-counts

Count multiple surveillance event categories separately for the same time period and location

- Parameters: camera-id, string, repeatable, Camera id; multiple values allowed per business CLI convention. Schema constraints: {"items.minLength":1}.; device-id, string, Device id; must come from cameras candidates or be explicitly provided by the user. Schema constraints: {"minLength":1}.; end-time*, string, Query end time; use a specific time including the date. Schema constraints: {"minLength":1}.; floor, string, repeatable, Smart-home floor; repeatable and combined with room into a floor-room location. Schema constraints: {"items.minLength":1}.; groups*, string, repeatable, values=human|known|stranger|pet|package|vehicle, Categories to count separately; specify at least two distinct values: human (general person events), known (known-face events), stranger (stranger-face events), pet (pets), package (packages), vehicle (vehicles). Each category is queried independently; events are not deduplicated by person. Schema constraints: {"minItems":2,"maxItems":6}.; limit, integer, default=10, min=0, max=9007199254740991, Maximum number of events to return; the business CLI defaults to 10, and 0 means no limit.; location, string, repeatable, Location filter; fuzzy-matches device location tags or device names and expands to cameras; repeatable. Schema constraints: {"items.minLength":1}.; request-id, string, Caller request ID; used to correlate audit logs. Schema constraints: {"minLength":1}.; room, string, repeatable, Smart-home room; repeatable and combined with floor into a floor-room location. Schema constraints: {"items.minLength":1}.; start-time*, string, Query start time; use a specific time including the date. Schema constraints: {"minLength":1}.; timezone, string, Timezone for the time range, e.g. Asia/Shanghai. Schema constraints: {"minLength":1}.
- Effect: read
- Approval: none
- Return highlights: Per-group status, count, and countSource; failed groups are not fabricated as zero, and without a backend total only the returned count and limit are reported.
- Permissions: unknown
- Prerequisites: unknown
- Error codes: unknown
- Stability: unknown
- Completion evidence: Verify the actual business result; a request ID, pending approval, or partial result is not full completion.

Invocation example:

~~~text
cli.invoke --cli ug-surveillance --action event-group-counts -- --start-time "2026-10-01T00:00:00+08:00" --end-time "2026-10-02T00:00:00+08:00" --groups human --groups pet
~~~

Sample output (synthetic illustration, not a real-device response):

~~~json
{
  "groups": [
    {
      "date": "2026-11-04",
      "status": "ok",
      "count": 3,
      "countSource": "backend"
    }
  ],
  "total": 3
}
~~~

##### event-timeline

Query event timeline by time and conditions; first choice for event queries

- Parameters: camera-id, string, repeatable, Camera id; multiple values allowed per business CLI convention. Schema constraints: {"items.minLength":1}.; device-id, string, Device id; must come from cameras candidates or be explicitly provided by the user. Schema constraints: {"minLength":1}.; end-time*, string, Query end time; use a specific time including the date. Schema constraints: {"minLength":1}.; floor, string, repeatable, Smart-home floor; repeatable and combined with room into a floor-room location. Schema constraints: {"items.minLength":1}.; identity-type, string, values=all|known|stranger, Face identity filter: all/known/stranger; only applies to AI face events (pair with HumanFace topic and ai source); non-face events will not match.; limit, integer, default=10, min=0, max=9007199254740991, Maximum number of events to return; the business CLI defaults to 10, and 0 means no limit.; location, string, repeatable, Location filter; fuzzy-matches device location tags or device names and expands to cameras; repeatable. Schema constraints: {"items.minLength":1}.; person-name, string, Filter by registered person name; only matches labeled faces; the server resolves it to face ids before filtering, and returns empty with a warning when no match. Schema constraints: {"minLength":1}.; request-id, string, Caller request ID; used to correlate audit logs. Schema constraints: {"minLength":1}.; room, string, repeatable, Smart-home room; repeatable and combined with floor into a floor-room location. Schema constraints: {"items.minLength":1}.; start-time*, string, Query start time; use a specific time including the date. Schema constraints: {"minLength":1}.; timezone, string, Timezone for the time range, e.g. Asia/Shanghai. Schema constraints: {"minLength":1}.; topic, string, repeatable, values=Human|HumanFace|Vehicle|Pet|Package, Event topic filter; common values Human, HumanFace, Vehicle, Pet, Package. Multiple values are OR-matched (repeat the flag).
- Effect: read
- Approval: none
- Return highlights: events, totalCount, isTruncated, and other event results with coverage information; truncated results do not cover the entire requested interval.
- Permissions: unknown
- Prerequisites: unknown
- Error codes: unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Invocation example:

~~~text
cli.invoke --cli ug-surveillance --action event-timeline -- --start-time "2026-08-10T00:00:00+08:00" --end-time "2026-08-10T23:59:59+08:00" --topic Human --topic HumanFace
~~~

Sample output (synthetic illustration, not a real-device response):

~~~json
{
  "events": [
    {
      "event_id": "event_1001",
      "camera_id": "camera_01",
      "start_time": 1793404800000,
      "type": "motion",
      "status": "processed"
    }
  ],
  "totalCount": 1,
  "isTruncated": false
}
~~~

##### face-detail

Get single face detail; requires face-id

- Parameters: face-id*, string, Face id; must come from faces or identity-resolve candidates or be explicitly provided by the user. Schema constraints: {"minLength":1}.; request-id, string, Caller request ID; used to correlate audit logs. Schema constraints: {"minLength":1}.
- Effect: read
- Approval: none
- Return highlights: Details for one face record
- Permissions: unknown
- Prerequisites: unknown
- Error codes: unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Invocation example:

~~~text
cli.invoke --cli ug-surveillance --action face-detail -- --face-id "face_123"
~~~

Sample output (synthetic illustration, not a real-device response):

~~~json
{
  "face_id": "face_01",
  "name": "Zhang San",
  "image_path": "/nas/surveillance/faces/face_01.jpg",
  "first_seen": 1793404800000,
  "last_seen": 1793491200000
}
~~~

##### faces

Query face library list; first choice for face candidates

- Parameters: camera-id, string, Camera id; multiple values allowed per business CLI convention. Schema constraints: {"minLength":1}.; identity-type, string, values=known|stranger|all, default="all", Identity type filter: known, stranger, or all.; page, integer, default=1, min=1, max=9007199254740991, Page number, starting at 1.; page-size, integer, default=20, min=1, max=100, Items per page; maximum 100.; request-id, string, Caller request ID; used to correlate audit logs. Schema constraints: {"minLength":1}.
- Effect: read
- Approval: none
- Return highlights: Face records and the `face-id` values required for follow-up details
- Permissions: unknown
- Prerequisites: unknown
- Error codes: unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Invocation example:

~~~text
cli.invoke --cli ug-surveillance --action faces -- --identity-type stranger
~~~

Sample output (synthetic illustration, not a real-device response):

~~~json
{
  "items": [
    {
      "face_id": "face_01",
      "name": "Zhang San",
      "image_path": "/nas/surveillance/faces/face_01.jpg",
      "count": 12
    }
  ],
  "total": 1
}
~~~

##### identity-resolve

Query and resolve identity by event, face, or plate; can obtain subject IDs automatically Without an ID, source is required; event sources also require time bounds.

- Parameters: camera-id, string, repeatable, Camera id; multiple values allowed per business CLI convention. Schema constraints: {"items.minLength":1}.; device-id, string, Device id; must come from cameras candidates or be explicitly provided by the user. Schema constraints: {"minLength":1}.; end-time, string, Query end time; use a specific time including the date. Schema constraints: {"minLength":1}.; event-id, string, repeatable, Event id; multiple values allowed per business CLI convention. Schema constraints: {"items.minLength":1}.; face-id, string, repeatable, Face id; multiple values allowed per business CLI convention. Schema constraints: {"items.minLength":1}.; floor, string, repeatable, Smart-home floor; repeatable and combined with room into a floor-room location. Schema constraints: {"items.minLength":1}.; identity-type, string, values=all|known|stranger, Face identity filter: all/known/stranger; only applies to AI face events (pair with HumanFace topic and ai source); non-face events will not match.; include-explanation, boolean, default=true, Whether to return an identity-resolution explanation; the business CLI defaults to true.; limit, integer, default=10, min=0, max=9007199254740991, Maximum number of events to return; the business CLI defaults to 10, and 0 means no limit.; location, string, repeatable, Location filter; fuzzy-matches device location tags or device names and expands to cameras; repeatable. Schema constraints: {"items.minLength":1}.; page, integer, min=1, max=9007199254740991, Page number, starting at 1.; page-size, integer, min=1, max=100, Items per page; maximum 100.; person-name, string, Filter by registered person name; only matches labeled faces; the server resolves it to face ids before filtering, and returns empty with a warning when no match. Schema constraints: {"minLength":1}.; plate-id, string, repeatable, Plate id; multiple values allowed per business CLI convention. Schema constraints: {"items.minLength":1}.; query, string, Plate number or partial plate keyword. Schema constraints: {"minLength":1}.; request-id, string, Caller request ID; used to correlate audit logs. Schema constraints: {"minLength":1}.; room, string, repeatable, Smart-home room; repeatable and combined with floor into a floor-room location. Schema constraints: {"items.minLength":1}.; source, string, values=event|face|plate, Subject-reference source: event (query events first), face (query face library first), or plate (query plate library first); omit when a subject ID is already known.; start-time, string, Query start time; use a specific time including the date. Schema constraints: {"minLength":1}.; timezone, string, Timezone for the time range, e.g. Asia/Shanghai. Schema constraints: {"minLength":1}.; topic, string, repeatable, values=Human|HumanFace|Vehicle|Pet|Package, Event topic filter; common values Human, HumanFace, Vehicle, Pet, Package. Multiple values are OR-matched (repeat the flag).
- Effect: read
- Approval: none
- Return highlights: Face or license-plate identity matches, confidence, and explanation
- Permissions: unknown
- Prerequisites: unknown
- Error codes: unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Invocation example:

~~~text
cli.invoke --cli ug-surveillance --action identity-resolve -- --event-id "evt_123"
~~~

Sample output (synthetic illustration, not a real-device response):

~~~json
{
  "resolved": true,
  "query": "person in a blue jacket",
  "matches": [
    {
      "target_type": "face",
      "target_id": "face_01",
      "name": "Zhang San",
      "confidence": 0.92,
      "reason": "Face features match the ledger record"
    }
  ]
}
~~~

##### vehicle-plate-detail

Get single vehicle plate detail; requires plate-id

- Parameters: plate-id*, string, Plate id; must come from vehicle-plates or identity-resolve candidates or be explicitly provided by the user. Schema constraints: {"minLength":1}.; request-id, string, Caller request ID; used to correlate audit logs. Schema constraints: {"minLength":1}.
- Effect: read
- Approval: none
- Return highlights: Details for one license-plate record
- Permissions: unknown
- Prerequisites: unknown
- Error codes: unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Invocation example:

~~~text
cli.invoke --cli ug-surveillance --action vehicle-plate-detail -- --plate-id "plate_123"
~~~

Sample output (synthetic illustration, not a real-device response):

~~~json
{
  "plate_id": "plate_01",
  "plate_number": "GD A12345",
  "owner": "Zhang San",
  "image_path": "/nas/surveillance/plates/plate_01.jpg",
  "first_seen": 1793404800000,
  "last_seen": 1793491200000
}
~~~

##### vehicle-plates

Query vehicle plate library list; first choice for plate candidates

- Parameters: camera-id, string, repeatable, Camera id; multiple values allowed per business CLI convention. Schema constraints: {"items.minLength":1}.; identity-type, string, values=known|stranger|all, default="all", Identity type filter: known, stranger, or all.; page, integer, default=1, min=1, max=9007199254740991, Page number, starting at 1.; page-size, integer, default=20, min=1, max=100, Items per page; maximum 100.; query, string, Plate number or partial plate keyword. Schema constraints: {"minLength":1}.; request-id, string, Caller request ID; used to correlate audit logs. Schema constraints: {"minLength":1}.
- Effect: read
- Approval: none
- Return highlights: License-plate records and the `plate-id` values required for follow-up details
- Permissions: unknown
- Prerequisites: unknown
- Error codes: unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Invocation example:

~~~text
cli.invoke --cli ug-surveillance --action vehicle-plates -- --identity-type all --query "Guangdong B"
~~~

Sample output (synthetic illustration, not a real-device response):

~~~json
{
  "items": [
    {
      "plate_id": "plate_01",
      "plate_number": "GD A12345",
      "owner": "Zhang San",
      "count": 5
    }
  ],
  "total": 1
}
~~~

### File Management (file)

#### ug-filesystem

Read and modify files and folders in the NAS file system.

- Full profile sub-expert: `file-agent`

##### cat

Read file content by path and optional byte range

- Parameters: length, integer, minimum=0, maximum=9007199254740991, Number of bytes to read; 0 reads to the end of the file; offset, integer, minimum=0, maximum=9007199254740991, Read start offset in bytes; 0 reads from the beginning of the file; path, string, Target file or folder path
- Effect: read
- Approval: none
- Return highlights: File content plus offset and truncation information
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Invocation example:

~~~text
cli.invoke --cli ug-filesystem --action cat -- --path "current" --offset 0 --length 4096
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "path": "/nas/docs/readme.txt",
  "content": "Sample text content",
  "offset": 0,
  "bytes_read": 18,
  "truncated": false
}
~~~

##### category

List accessible root-node paths and directory children; supports favorites, personal folders (user root directory), shared folders, other users' folders, external devices, mirrors, and shared directories

- Parameters: limit, integer, minimum=0, maximum=9007199254740991, Maximum number of returned entries; 0 means unlimited; permission, number, enum=0|2|3|4, Shared-permission filter: 0=all, 2=read-only, 3=read-write, 4=read-only and read-write; root-type, integer, minimum=1, maximum=9, 1: favorites, 2: personal folder (user root directory), 3: shared folder, 4: another user's folder, 6: external device, 7: mirror, 8: shared directory
- Effect: read
- Approval: none
- Return highlights: File candidates grouped by root type
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Invocation example:

~~~text
cli.invoke --cli ug-filesystem --action category -- --root-type 1 --limit 100
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "category": "document",
  "items": [
    {
      "path": "/nas/docs/annual-report.pdf",
      "name": "annual-report.pdf",
      "type": "file",
      "size": 204800,
      "btime": 1793404800000,
      "ctime": 1793404800000,
      "mtime": 1793491200000
    }
  ],
  "total": 1
}
~~~

##### chtimes

Modify file or directory timestamps Provide at least one timestamp to change.

- Parameters: atime, integer, minimum=0, maximum=9007199254740991, Access timestamp (Unix seconds); mtime, integer, minimum=0, maximum=9007199254740991, Modification timestamp (Unix seconds); path, string, Target file or folder path
- Effect: state-change
- Approval: gateway
- Return highlights: The result of changing file timestamps
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Invocation example:

~~~text
cli.invoke --cli ug-filesystem --action chtimes -- --path "/nas/a.txt" --mtime 1760000000
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "path": "/nas/docs/annual-report.pdf",
  "status": "success",
  "atime": 1793404800000,
  "mtime": 1793491200000
}
~~~

##### cpmv

Copy or move one file or folder into a target folder; automatically creates the destination folder

- Parameters: action-type, number, enum=0|1|3, Conflict handling type: 0=ignore (default), 1=overwrite, 3=rename; dst, string, Target directory path (must be a folder); must use a NAS absolute path recognized by the file service; overwrite, boolean, Whether to overwrite when the target already exists; src, string, Path of the file or folder to copy/move (single path); type, string, enum=move|copy, Copy/move type: move=move (default), copy=copy
- Effect: state-change
- Approval: gateway
- Return highlights: The real destination and status after copying or moving
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Invocation example:

~~~text
cli.invoke --cli ug-filesystem --action cpmv -- --src "/nas/a.txt" --dst "/nas/archive" --type move
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "operation": "move",
  "source": "/nas/docs/annual-report.pdf",
  "target": "/nas/archive/annual-report.pdf",
  "status": "success"
}
~~~

##### del

Move ordinary files or folders to the recycle bin. Deleting shared folders themselves is unsupported; ask the user to delete them manually in Shared Folder Management

- Parameters: path, string, Target file or folder path
- Effect: state-change
- Approval: gateway
- Return highlights: The deletion or Recycle Bin receipt, including `final_path` when available for recovery
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Invocation example:

~~~text
cli.invoke --cli ug-filesystem --action del -- --path "/nas/a.txt"
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "path": "/nas/tmp/draft.txt",
  "status": "success",
  "final_path": "/nas/.recycle/draft.txt"
}
~~~

##### echo

Write content to an existing file; automatically creates the destination folder

- Parameters: content, string, UTF-8 text to write; empty means write empty content; offset, integer, minimum=0, maximum=9007199254740991, Write start offset in bytes in patch mode; path, string, Target file or folder path; write-mode, string, enum=overwrite|append|patch, Write mode: overwrite=overwrite (default), append=append, patch=write by offset
- Effect: state-change
- Approval: gateway
- Return highlights: The number of bytes written and the resulting file state
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Invocation example:

~~~text
cli.invoke --cli ug-filesystem --action echo -- --path "/nas/a.txt" --content "hello" --write-mode overwrite
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "path": "/nas/tmp/note.txt",
  "bytes": 12,
  "status": "success"
}
~~~

##### find

Find files or folders under a bounded root sort is required when sort-by is supplied.

- Parameters: date-type, integer, minimum=0, maximum=3, Time type: 0=unspecified, 1=creation time, 2=modification time, 3=access time; end-timestamp, integer, minimum=0, maximum=9007199254740991, End timestamp (Unix seconds), 0 means unlimited; limit, integer, minimum=0, maximum=9007199254740991, Maximum number of returned entries; 0 means unlimited; max-depth, integer, minimum=0, maximum=9007199254740991, Maximum search depth; 0 means unlimited; max-size, integer, minimum=0, maximum=9007199254740991, Maximum file size (KB), 0 means unlimited; min-size, integer, minimum=0, maximum=9007199254740991, Minimum file size (KB), 0 means unlimited; path, string, Search root directory path; pattern, string, Match pattern using the server-supported glob semantics; empty matches all; sort, string, enum=asc|dsc, Sort direction: asc=ascending, dsc=descending. Must not be provided alone; a lone value is ignored; sort-by, string, enum=mtime|btime|ctime|size, Sort field: mtime/btime/ctime/size; --sort is required when this is provided; start-timestamp, integer, minimum=0, maximum=9007199254740991, Start timestamp (Unix seconds), 0 means unlimited; type, string, enum=all|dir|file|image|video|audio|archive|documents|font|application, Search category: all/dir/file/image/video/audio/archive/documents/font/application
- Effect: read
- Approval: none
- Return highlights: A bounded file list with real paths and available `fileId` values
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Invocation example:

~~~text
cli.invoke --cli ug-filesystem --action find -- --path "/nas/docs" --pattern "*.pdf" --type file --max-depth 1
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "items": [
    {
      "path": "/nas/docs/annual-report.pdf",
      "name": "annual-report.pdf",
      "type": "file",
      "size": 204800,
      "btime": 1793404800000,
      "ctime": 1793404800000,
      "mtime": 1793491200000
    },
    {
      "path": "/nas/docs/archive",
      "name": "archive",
      "type": "directory",
      "size": 4096,
      "btime": 1793404800000,
      "ctime": 1793404800000,
      "mtime": 1793491200000
    }
  ],
  "total": 2,
  "truncated": false
}
~~~

##### get-dir-size

Calculate the total size of regular files under a directory or path

- Parameters: max-depth, integer, minimum=0, maximum=9007199254740991, Maximum recursion depth; omit to traverse all subdirectories.; path, string, File or folder path to measure
- Effect: read
- Approval: none
- Return highlights: Total size of regular files under the requested path
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: Verify the actual business result; a request ID, pending approval or partial result is not full completion.

Invocation example:

~~~text
cli.invoke --cli ug-filesystem --action get-dir-size -- --path "/nas/docs"
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "path": "/nas/docs",
  "size": 10485760,
  "file_count": 128
}
~~~

##### getfattr

Read extended attributes from files or folders field and all are mutually exclusive.

- Parameters: all, boolean, Query all extended attributes; mutually exclusive with --field; field, string, Extended attribute field name; when empty and --all is not passed, all extended attributes are queried by default Schema constraints: {"minLength":1}.; path, string, Target file or folder path
- Effect: read
- Approval: none
- Return highlights: Extended file attributes
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Invocation example:

~~~text
cli.invoke --cli ug-filesystem --action getfattr -- --path "/nas/a.txt" --all true
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "path": "/nas/docs/annual-report.pdf",
  "attributes": {
    "user.tag": "important",
    "user.owner": "team-a"
  }
}
~~~

##### ls

List direct or recursive folder contents sort is required when sort-by is supplied.

- Parameters: limit, integer, minimum=0, maximum=9007199254740991, Maximum number of returned entries; 0 means unlimited; max-depth, integer, minimum=0, maximum=9007199254740991, Maximum recursion depth; with --recursive, 0 means unlimited; ignored when --recursive is not enabled; path, string, Target file or folder path; recursive, boolean, Recursively traverse subdirectories (equivalent to tree / max_depth controlled by --max-depth); sort, string, enum=asc|dsc, Sort direction: asc=ascending, dsc=descending. Must not be provided alone; a lone value is ignored; sort-by, string, enum=mtime|btime|ctime|size, Sort field: mtime/btime/ctime/size; --sort is required when this is provided
- Effect: read
- Approval: none
- Return highlights: Folder entries with real names, paths, and available `fileId` values
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Invocation example:

~~~text
cli.invoke --cli ug-filesystem --action ls -- --path "/nas/docs" --limit 100
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "path": "/nas/docs",
  "items": [
    {
      "path": "/nas/docs/annual-report.pdf",
      "name": "annual-report.pdf",
      "type": "file",
      "size": 204800,
      "btime": 1793404800000,
      "ctime": 1793404800000,
      "mtime": 1793491200000
    },
    {
      "path": "/nas/docs/archive",
      "name": "archive",
      "type": "directory",
      "size": 4096,
      "btime": 1793404800000,
      "ctime": 1793404800000,
      "mtime": 1793491200000
    }
  ],
  "total": 2
}
~~~

##### md5sum

Calculate file MD5 checksums

- Parameters: path, string, Target file or folder path
- Effect: read
- Approval: none
- Return highlights: The MD5 digest
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Invocation example:

~~~text
cli.invoke --cli ug-filesystem --action md5sum -- --path "/nas/a.bin"
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "path": "/nas/docs/annual-report.pdf",
  "md5": "9e107d9d372bb6826bd81d3542a419d6"
}
~~~

##### mkdir

Create one or more ordinary folders inside an existing directory; use share-mkdir to create a NAS shared folder

- Parameters: mode, string, Permission mode, e.g. 0644 or 0755; empty means the server uses the default permission Schema constraints: {"minLength":1}.; parents, boolean, Recursively create parent directories (equivalent to mkdir -p / makeall=true); path, string, Target file or folder path
- Effect: state-change
- Approval: gateway
- Return highlights: The created folder path and status
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Invocation example:

~~~text
cli.invoke --cli ug-filesystem --action mkdir -- --path "/nas/docs/contracts" --parents true
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "path": "/nas/docs/new-folder",
  "status": "success",
  "created": true
}
~~~

##### rename

Rename a file or folder

- Parameters: new-name*, string, New file or folder name Schema constraints: {"minLength":1}.; path, string, Path of the item to rename
- Effect: state-change
- Approval: gateway
- Return highlights: The original name, new name, and execution status
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Invocation example:

~~~text
cli.invoke --cli ug-filesystem --action rename -- --path "/nas/docs/a.txt" --new-name "b.txt"
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "old_name": "draft.txt",
  "new_name": "final.txt",
  "path": "/nas/docs/final.txt",
  "status": "success"
}
~~~

##### restore

Restore files or folders from recycle bin

- Parameters: path*, string, Target file or folder path Schema constraints: {"minLength":1}.
- Effect: state-change
- Approval: gateway
- Return highlights: The restored destination and status
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Invocation example:

~~~text
cli.invoke --cli ug-filesystem --action restore -- --path "/home/user/#recycle/a.txt"
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "final_path": "/nas/.recycle/draft.txt",
  "restored_path": "/nas/docs/draft.txt",
  "status": "success"
}
~~~

##### sha256sum

Calculate file SHA256 checksums

- Parameters: path, string, Target file or folder path
- Effect: read
- Approval: none
- Return highlights: The SHA-256 digest
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Invocation example:

~~~text
cli.invoke --cli ug-filesystem --action sha256sum -- --path "/nas/a.bin"
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "path": "/nas/docs/annual-report.pdf",
  "sha256": "9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08"
}
~~~

##### share-mkdir

Create a NAS shared folder

- Parameters: allow-only-admin-recycle, boolean, Whether to allow only administrators to empty the recycle bin; enable-recycle, boolean, Whether to enable the recycle bin for the shared directory; folder-name*, string, Shared folder name Schema constraints: {"minLength":1}.; network-places-hide, boolean, Whether to hide the shared directory in network places; no-permission-hide, boolean, Whether to hide the shared directory from users without permission; quota-bytes, integer, minimum=0, maximum=9007199254740991, Shared folder quota in bytes; 0 means unlimited; quota-unit, integer, minimum=-9007199254740991, maximum=9007199254740991, Quota unit (optional, passed per the backend int8 convention); volume, string, Shared volume name (optional), e.g. volume1 or /volume1; omit if the user has not specified it
- Effect: state-change
- Approval: gateway
- Return highlights: The shared-folder creation status and actual attributes
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Invocation example:

~~~text
cli.invoke --cli ug-filesystem --action share-mkdir -- --volume "volume1" --folder-name "team"
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "path": "/nas/share/team",
  "status": "success",
  "permissions": "755"
}
~~~

##### stat

Inspect single-path type, size, time, and related attributes

- Parameters: path, string, Target file or folder path
- Effect: read
- Approval: none
- Return highlights: The real path, type, size, timestamps, and other stat information
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Invocation example:

~~~text
cli.invoke --cli ug-filesystem --action stat -- --path "current"
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "path": "/nas/docs/annual-report.pdf",
  "name": "annual-report.pdf",
  "type": "file",
  "size": 204800,
  "btime": 1793404800000,
  "ctime": 1793404800000,
  "mtime": 1793491200000,
  "mode": "644"
}
~~~

##### touch

Create a file with optional initial content; automatically creates the destination folder

- Parameters: content, string, UTF-8 text to write when creating the file; empty means create an empty file; mode, string, Permission mode, e.g. 0644 or 0755; empty means the server uses the default permission Schema constraints: {"minLength":1}.; path, string, Target file or folder path
- Effect: state-change
- Approval: gateway
- Return highlights: The created file and write status
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Invocation example:

~~~text
cli.invoke --cli ug-filesystem --action touch -- --path "/nas/new.txt" --content "hello"
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "path": "/nas/docs/todo.txt",
  "status": "success",
  "created": true
}
~~~

#### ug-filemgr

Query media information and manage file tags.

- Full profile sub-expert: `file-agent`

##### mediainfo

Read EXIF and media metadata for one file

- Parameters: intranet-share-id, integer, minimum=0, maximum=9007199254740991, Internal share ID; pass 0 for non-share scenarios; path, string, Absolute media file path
- Effect: read
- Approval: none
- Return highlights: Media metadata
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Invocation example:

~~~text
cli.invoke --cli ug-filemgr --action mediainfo -- --path "/nas/a.mp4"
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "path": "/nas/video/forest-journey.mkv",
  "duration_ms": 7200000,
  "width": 1920,
  "height": 1080,
  "video_codec": "h264",
  "audio_codec": "aac",
  "bitrate": 8000000
}
~~~

##### scan-dedupe

Scan roots for duplicate files grouped by hash

- Parameters: path, string, repeatable, Scan root path, repeatable; scope, string, enum=all|documents|images|videos|audio, Scan scope: all/documents/images/videos/audio
- Effect: read
- Approval: none
- Return highlights: Duplicate groups and candidates
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Invocation example:

~~~text
cli.invoke --cli ug-filemgr --action scan-dedupe -- --path "/nas/photos" --scope images
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "groups": [
    {
      "hash": "sha256:6b3f1c2e",
      "size": 204800,
      "files": [
        "/nas/docs/annual-report.pdf",
        "/nas/docs/copy/annual-report.pdf"
      ]
    }
  ],
  "total_groups": 1,
  "total_files": 2
}
~~~

##### tag-add

Create one or more user tags

- Parameters: colour, string, Tag colour, e.g. #FFFFFF Schema constraints: {"minLength":1}.; tag-id*, string, Tag ID or name (looked up by ID first, then by name; created by name if neither exists) Schema constraints: {"minLength":1}.
- Effect: state-change
- Approval: gateway
- Return highlights: The real result of the tag-add operation
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Invocation example:

~~~text
cli.invoke --cli ug-filemgr --action tag-add -- --tag-id "Important" --colour "#ff0000"
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "status": "success",
  "tag_id": 12,
  "name": "Travel",
  "file_count": 0
}
~~~

##### tag-add-file

Bind one tag to files

- Parameters: path, string, repeatable, List of target paths, repeatable; tag-id*, string, Tag ID or name (looked up by ID first, then by name) Schema constraints: {"minLength":1}.
- Effect: state-change
- Approval: gateway
- Return highlights: The real result of the tag-add-file operation
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Invocation example:

~~~text
cli.invoke --cli ug-filemgr --action tag-add-file -- --path "/nas/a.pdf" --tag-id "1"
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "status": "success",
  "tag_id": 12,
  "path": "/nas/photo/seaside.jpg"
}
~~~

##### tag-delete

Delete a user tag

- Parameters: tag-id*, string, Tag ID or name (looked up by ID first, then by name) Schema constraints: {"minLength":1}.
- Effect: state-change
- Approval: gateway
- Return highlights: The real result of the tag-delete operation
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Invocation example:

~~~text
cli.invoke --cli ug-filemgr --action tag-delete -- --tag-id "1"
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "status": "success",
  "tag_id": 12,
  "name": "Old Tag"
}
~~~

##### tag-delete-file

Remove one tag from files

- Parameters: path, string, repeatable, List of target paths, repeatable; tag-id*, string, Tag ID or name (looked up by ID first, then by name) Schema constraints: {"minLength":1}.
- Effect: state-change
- Approval: gateway
- Return highlights: The real result of the tag-delete-file operation
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Invocation example:

~~~text
cli.invoke --cli ug-filemgr --action tag-delete-file -- --path "/nas/a.pdf" --tag-id "1"
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "status": "success",
  "tag_id": 12,
  "path": "/nas/photo/seaside.jpg"
}
~~~

##### tag-filter

Filter files by tags, paths, and user

- Parameters: path, string, repeatable, List of target paths, repeatable; recursive, boolean, Whether to recurse during path filtering; tag-id*, string, repeatable, List of tag IDs, repeatable Schema constraints: {"items.pattern":"^\\d+$","minItems":1}.
- Effect: read
- Approval: none
- Return highlights: Files matching the requested tags
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Invocation example:

~~~text
cli.invoke --cli ug-filemgr --action tag-filter -- --tag-id "1" --path "/nas/docs"
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "items": [
    {
      "path": "/nas/photo/seaside.jpg",
      "name": "seaside.jpg"
    }
  ],
  "total": 1
}
~~~

##### tag-get

Get one tag by id

- Parameters: tag-id*, integer, maximum=9007199254740991, Tag ID Schema constraints: {"exclusiveMinimum":0}.
- Effect: read
- Approval: none
- Return highlights: Details for one tag
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Invocation example:

~~~text
cli.invoke --cli ug-filemgr --action tag-get -- --tag-id 1
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "tag_id": 12,
  "name": "Travel",
  "color": "#4CAF50",
  "file_count": 3
}
~~~

##### tag-get-by-name

Get one tag by name

- Parameters: name*, string, Tag name Schema constraints: {"minLength":1}.
- Effect: read
- Approval: none
- Return highlights: Tags with the requested name
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Invocation example:

~~~text
cli.invoke --cli ug-filemgr --action tag-get-by-name -- --name "Important"
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "items": [
    {
      "tag_id": 12,
      "name": "Travel",
      "file_count": 3
    }
  ],
  "total": 1
}
~~~

##### tag-get-file

Get tags bound to files

- Parameters: path, string, repeatable, List of target paths, repeatable
- Effect: read
- Approval: none
- Return highlights: Tags assigned to the requested files
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Invocation example:

~~~text
cli.invoke --cli ug-filemgr --action tag-get-file -- --path "/nas/a.pdf"
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "path": "/nas/photo/seaside.jpg",
  "items": [
    {
      "tag_id": 12,
      "name": "Travel"
    }
  ],
  "total": 1
}
~~~

##### tag-list

List current user tags

- Parameters: None
- Effect: read
- Approval: none
- Return highlights: All tags
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Invocation example:

~~~text
cli.invoke --cli ug-filemgr --action tag-list
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "items": [
    {
      "tag_id": 12,
      "name": "Travel",
      "file_count": 3
    }
  ],
  "total": 1
}
~~~

##### tag-list-file

List files bound to one tag

- Parameters: tag-id*, integer, maximum=9007199254740991, Tag ID Schema constraints: {"exclusiveMinimum":0}.
- Effect: read
- Approval: none
- Return highlights: Files assigned to the requested tag
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Invocation example:

~~~text
cli.invoke --cli ug-filemgr --action tag-list-file -- --tag-id 1
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "tag_id": 12,
  "items": [
    {
      "path": "/nas/photo/seaside.jpg",
      "name": "seaside.jpg"
    }
  ],
  "total": 1
}
~~~

##### tag-set

Modify a user tag Provide at least one of name or colour.

- Parameters: colour, string, Tag colour, e.g. #FFFFFF Schema constraints: {"minLength":1}.; name, string, Tag name Schema constraints: {"minLength":1}.; tag-id*, integer, maximum=9007199254740991, Tag ID Schema constraints: {"exclusiveMinimum":0}.
- Effect: state-change
- Approval: gateway
- Return highlights: The real result of the tag-set operation
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Invocation example:

~~~text
cli.invoke --cli ug-filemgr --action tag-set -- --tag-id 1 --name "Important"
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "status": "success",
  "tag_id": 12,
  "name": "Travel",
  "color": "#2196F3"
}
~~~

#### file-workflow

Plan and execute file organization, move, and deletion workflows.

- Full profile sub-expert: `file-agent`

##### batch-del

Delete multiple files

- Parameters: paths*, string, `paths*` string; the value must be a JSON string array. Schema constraints: {"minLength":1}.
- Effect: state-change
- Approval: workflow
- Return highlights: Deletion status, success/failure counts and restoreId; restoration uses the actual returned restoreId.
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Invocation example:

~~~text
cli.invoke --cli file-workflow --action batch-del -- --paths '["file:1","file:2"]'
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "status": "completed",
  "succeeded": 2,
  "failed": 0,
  "restoreId": "restore_20261105_001"
}
~~~

##### batch-move

Move or rename multiple files; automatically creates the destination folder Conditional requirements and mutually exclusive batch modes are checked by the workflow; do not mix explicit items with directory rules.

- Parameters: actionType, number, enum=0|1|3, `actionType`; data, string, `data` JSON string Schema constraints: {"minLength":1}.; dateField, string, enum=atime|btime|ctime|mtime, `dateField`=`atime|btime|ctime|mtime`; destination, string, `destination`. a valid invocation form is required at runtime.; prefix, string, Filename prefix. Schema constraints: {"minLength":1}.; renameBy, string, enum=date-prefix|date-suffix, `renameBy`; root, string, `root`; sourceDir, string, `sourceDir` Schema constraints: {"minLength":1}.
- Effect: state-change
- Approval: workflow
- Return highlights: completed/partial_failed/failed/rejected status with bounded success, failure and conflict details.
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Invocation example:

~~~text
cli.invoke --cli file-workflow --action batch-move -- --root "current" --renameBy "date-prefix" --dateField "mtime"
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "status": "completed",
  "succeeded": 2,
  "failed": 0,
  "conflicts": [],
  "items": [
    {
      "source": "/nas/tmp/draft.txt",
      "target": "/nas/docs/draft.txt",
      "status": "success"
    }
  ]
}
~~~

##### batch-restore

Restore multiple deleted files

- Parameters: id*, string, restoreId returned by batch-del Schema constraints: {"minLength":1}.
- Effect: state-change
- Approval: workflow
- Return highlights: Restore status and success/failure counts.
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: Verify the actual business result; a request ID, pending approval or partial result is not full completion.

Invocation example:

~~~text
cli.invoke --cli file-workflow --action batch-restore -- --id "<restoreId>"
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "status": "completed",
  "succeeded": 2,
  "failed": 0
}
~~~

##### batch-transfer

Copy or move an explicit batch of real files after workflow approval. data is a JSON array of type/src/dst items; all items must be copy or all move, with absolute dst paths.

- Parameters: actionType, number, enum=0|1|3, Conflict handling: 0, 1 or 3; applied by the workflow.; data*, string, JSON-encoded transfer items; use real source and destination values. Schema constraints: {"minLength":1}.
- Effect: state-change
- Approval: workflow
- Return highlights: Copy/move status and success/failure counts; all items in a batch use the same operation.
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: Verify the actual business result; a request ID, pending approval or partial result is not full completion.

Invocation example:

~~~text
cli.invoke --cli file-workflow --action batch-transfer -- --data '[{"type":"copy","src":"/nas/a.txt","dst":"/nas/archive/a.txt"}]'
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "status": "completed",
  "operation": "copy",
  "succeeded": 2,
  "failed": 0
}
~~~

##### get-user-dir

Get the current user's home folder

- Parameters: None
- Effect: read
- Approval: none
- Return highlights: The `fileId` and real `path` of the user's personal folder
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Invocation example:

~~~text
cli.invoke --cli file-workflow --action get-user-dir
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "fileId": "dir_1001",
  "path": "/nas/user/1001"
}
~~~

##### run

Run an approved file operation plan

- Parameters: id*, string, `id*` string; must come from `start.data.id`. Schema constraints: {"pattern":"^([0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-8][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}|00000000-0000-0000-0000-000000000000|ffffffff-ffff-ffff-ffff-ffffffffffff)$","format":"uuid"}.
- Effect: state-change
- Approval: workflow
- Return highlights: The workflow `id`, `status`, `total`, `succeeded`, `failed`, and bounded detail list
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Invocation example:

~~~text
cli.invoke --cli file-workflow --action run -- --id "00000000-0000-4000-8000-000000000001"
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "id": "workflow_001",
  "status": "completed",
  "total": 3,
  "succeeded": 3,
  "failed": 0,
  "items": [
    {
      "index": 1,
      "status": "success"
    }
  ]
}
~~~

##### start

Create a file operation plan Organization and deduplication parameters are validated by kind and must not be mixed.

- Parameters: actionType, number, enum=0|1|3, Conflict handling: 0, 1 or 3; applied by the workflow.; by, string, enum=type|atime|btime|ctime|mtime|size|photo_shooting_date|image_resolution|audio_duration|video_duration|video_resolution|extname, `by`=`type|btime|ctime|mtime|size|image_resolution|audio_duration|video_duration|video_resolution`; date-span, string, Date grouping interval.; destination, string, `destination`; end-time, string, End of the requested time range. Schema constraints: {"minLength":1}.; filter, string, `filter` Schema constraints: {"minLength":1}.; keep-by, string, enum=latest|oldest, `keep-by`=`latest|oldest`.; keep-rule, string, User rule for selecting files to retain. Schema constraints: {"minLength":1}.; kind*, string, enum=organize|deduplication, `kind*`=`organize|deduplication`; lang, string, `lang` Schema constraints: {"minLength":1}.; name-rule, string, User naming rule. Schema constraints: {"minLength":1}.; scope, string, enum=all|documents|images|videos|audio, `scope`=`all|documents|images|videos|audio`; size-rule, string, User file-size grouping rule. Schema constraints: {"minLength":1}.; start-time, string, Start of the requested time range. Schema constraints: {"minLength":1}.; target, string, `target*`; type-filter, string, File type filter. Schema constraints: {"minLength":1}.; type-rule, string, `type-rule` Schema constraints: {"minLength":1}.
- Effect: read
- Approval: none
- Return highlights: The workflow `id`, `status=planned`, and plan summary
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Invocation example:

~~~text
cli.invoke --cli file-workflow --action start -- --kind organize --target "/nas/docs" --lang "Chinese" --by type
~~~

Example output (synthetic illustration, not a real-device receipt):

~~~json
{
  "id": "workflow_001",
  "status": "planned",
  "plan": {
    "operationCount": 3,
    "groupCount": 2,
    "summary": "Organize 3 files by file type"
  }
}
~~~

### Document (document)

#### ug-document

Read, query, extract, translate, reconcile, and draft documents.

- full profile sub-expert: `document-agent`

##### extract

Structured extraction/OCR (9 schemas: invoice/contract/receipt/...), dedupe and low-confidence VLM review

- Parameters: body-cap, integer, minimum=1000, maximum=9007199254740991, Max characters of body text to read per document (defaults by content-scope).; content-scope, string, values=auto|preview|full, default="auto", Read scope: auto (default) / preview (sampled) / full (higher body cap).; dedupe, boolean, default=true, Whether to dedupe by business signals and flag suspicious copies (default on).; file, string, repeatable, Real document or directory path(s); pass multiple --file. Directories are expanded.; max-files, integer, minimum=1, maximum=500, default=60, Max number of documents to process (default 60).; query*, string, The user's request (naming the fields/doc type to extract), passed verbatim. Schema constraints: {"minLength":1}.; schema, string, values=auto|invoice|contract|expense|receipt|medical-report|purchase_order|mixed|mixed_reconciliation, default="auto", Extraction template: invoice / contract / expense / receipt / medical-report / purchase_order / mixed / mixed_reconciliation, decided by the caller from the document type. Defaults to auto, which classifies each document from its body text.
- Effect: read
- Approval: none
- Return highlights: Structured extracted data, sources, coverage, and failures
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Example call:

~~~text
cli.invoke --cli ug-document --action extract -- --query "Extract invoice information" --file "/nas/invoice.pdf" --schema invoice
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "items": [
    {
      "file": "/nas/docs/contract.pdf",
      "fields": [
        {
          "name": "Amount",
          "value": "1000.00"
        },
        {
          "name": "Date",
          "value": "2026-10-01"
        }
      ]
    }
  ],
  "coverage": {
    "complete": true,
    "files": 1
  },
  "failures": []
}
~~~

##### metadata

Inspect document size, time, pages, scanned-doc detection and directory overview

- Parameters: directory-limit, integer, minimum=1, maximum=9007199254740991, default=200, Max entries to list for the directory overview (default 200).; file, string, repeatable, Real document or directory path(s); pass multiple --file for multiple targets.; include-pages, boolean, default=true, Whether to extract full text to derive page count and scanned-doc detection (default on; set false to disable).
- Effect: read
- Approval: none
- Return highlights: File or folder metadata, page counts, and coverage information
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Example call:

~~~text
cli.invoke --cli ug-document --action metadata -- --file "/nas/a.pdf"
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "items": [
    {
      "file": "/nas/docs/annual-report.pdf",
      "page_count": 12,
      "size": 204800,
      "type": "document"
    }
  ],
  "coverage": {
    "complete": true
  }
}
~~~

##### page-count

Count pages of a real NAS document

- Parameters: file, string, repeatable, Real document path(s); pass multiple --file for multiple files.
- Effect: read
- Approval: none
- Return highlights: `items[].file`, `items[].page_count`
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Example call:

~~~text
cli.invoke --cli ug-document --action page-count -- --file "/nas/a.pdf"
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "items": [
    {
      "file": "/nas/docs/annual-report.pdf",
      "page_count": 12
    }
  ],
  "total": 1
}
~~~

##### qa

Real-document QA/summary/comparison/locate/clause with source citations and coverage

- Parameters: answer-mode, string, values=direct|list|table|prose, Answer shape: direct/list/table/prose; defaults by intent.; body-cap, integer, minimum=1000, maximum=9007199254740991, Max characters of body text to read per document (defaults by content-scope).; content-scope, string, values=auto|preview|full, default="auto", Evidence scope: auto (default) / preview (sampled) / full (chunked full-text read, needs model).; entities, string, repeatable, Entities/keywords to focus on; pass multiple for match weighting.; evidence-mode, string, values=balanced|focused|broad, Evidence mode: balanced/focused/broad; defaults by intent.; file, string, repeatable, Real document or directory path(s); pass multiple --file. Directories are expanded to supported documents.; intent, string, values=qa|content_read|extraction|period|condition|comparison|summary|outline|semantic_lookup|locate_content, Question type: qa/summary/comparison/period/condition/extraction/locate_content/content_read/outline/semantic_lookup. Decided by the caller from the question; drives evidence recall and answer shape. Treated as qa when omitted (no longer guessed from the query).; keywords, string, Optional body-search keywords separated by commas (including Chinese commas). Preserve complete concepts, include synonyms and every requested topic, e.g. confidentiality obligation,non-disclosure,confidentiality clause. Any keyword may match; more distinct matches rank first. Fall back to query only when absent, blank, or no keyword matches any loaded document body. Ignored for summary, outline, and content_read.; max-files, integer, minimum=1, maximum=200, default=60, Max number of documents to process (default 60).; query*, string, The user's original question, passed verbatim without rewriting. Schema constraints: {"minLength":1}.; top-k, integer, minimum=1, maximum=20, Max number of evidence items to return (auto-tuned by intent when omitted).
- Effect: read
- Approval: none
- Return highlights: Document QA result including answer_draft, context_markdown and citations; report missing sources or partial reads.
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Example call:

~~~text
cli.invoke --cli ug-document --action qa -- --query "What is the payment date in the contract?" --file "/nas/contract.pdf"
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "answer_draft": "According to the document, the contract amount is 1000.00 CNY and it was signed on 2026-10-01.",
  "context_markdown": "Contract amount: 1000.00 CNY\nSigned on: 2026-10-01",
  "citations": [
    {
      "file": "/nas/docs/contract.pdf",
      "page": 3
    }
  ],
  "coverage": {
    "complete": true
  }
}
~~~

##### reconcile

Contract vs invoice amount consistency reconciliation (deterministic, multi-contract sum)

- Parameters: file, string, repeatable, Contract and invoice/receipt path(s); pass multiple --file. Partitioned by invoice signals.; max-files, integer, minimum=1, maximum=200, default=60, Max number of documents to process (default 60).; query, string, Reconciliation request, passed verbatim.
- Effect: read
- Approval: none
- Return highlights: Amount reconciliation results, discrepancies, sources, and coverage
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Example call:

~~~text
cli.invoke --cli ug-document --action reconcile -- --query "Reconcile contract and invoice amounts" --file "/nas/contract.pdf" --file "/nas/invoice.pdf"
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "matches": [
    {
      "item": "Invoice A",
      "expected": 1000,
      "actual": 1000,
      "status": "matched"
    }
  ],
  "differences": [
    {
      "item": "Invoice B",
      "expected": 500,
      "actual": 480,
      "difference": -20
    }
  ],
  "coverage": {
    "complete": true
  }
}
~~~

##### translate

Document translation producing a draft copy (original untouched); target/bilingual language

- Parameters: body-cap, integer, minimum=1000, maximum=9007199254740991, Max characters of body text to read (default 800000).; content, string, Pre-translated content to write directly as a copy (skips the model).; extract-only, boolean, default=false, Return read body only; no model call, no copy written.; file, string, repeatable, Real document or directory path(s); pass multiple --file.; max-files, integer, minimum=1, maximum=5, default=5, Max number of documents to process (default 5).; query, string, Translation request (with target language/style), passed verbatim.; source-title, string, Title used when writing a copy with --content.; style, string, Translation style, e.g. natural / business-formal / bilingual; auto when omitted.; target-lang, string, Target language code or name; explicitly pass a non-empty value. Schema constraints: {"minLength":1}.
- Effect: mixed
- Approval: gateway
- Return highlights: Single-file translation result or batch results/output_files; verify outputs and partial failures for the actual branch.
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Example call:

~~~text
cli.invoke --cli ug-document --action translate -- --query "Translate into English" --file "/nas/a.docx" --target-lang en
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "mode": "single",
  "output_file": "/nas/docs/contract.en.docx",
  "results": [
    {
      "file": "/nas/docs/contract.docx",
      "status": "success"
    }
  ],
  "coverage": {
    "complete": true
  }
}
~~~

##### writing

Document writing/polish/rewrite/expand/compress/outline/minutes, producing a draft copy

- Parameters: body-cap, integer, minimum=1000, maximum=9007199254740991, Max characters of body text to read (default 24000).; content, string, Finished content to clean and write directly as a copy.; content-scope, string, values=auto|preview|full, default="auto", Scope: auto (default) / preview (sampled synthesis) / full (read full text).; extract-only, boolean, default=false, Return read body only; no model call, no copy written.; file, string, repeatable, Real document or directory path(s); pass multiple --file.; max-files, integer, minimum=1, maximum=200, default=60, Max number of documents to process (default 60).; max-length, integer, minimum=1, maximum=9007199254740991, Target length (max character count).; query, string, Writing request, passed verbatim.; source-title, string, Title used when writing a copy with --content.; style, string, values=professional|formal|concise|friendly, Style: professional/formal/concise/friendly.; task, string, values=outline|polish|rewrite|expand|compress|draft|minutes, Task: outline/polish/rewrite/expand/compress/draft/minutes; inferred when omitted.; template, string, values=management-summary, Template: management-summary (management summary structure).
- Effect: mixed
- Approval: gateway
- Return highlights: `mode`, `draft`, `output_file`, `task`, `processing_mode`, coverage, sources, safety
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Example call:

~~~text
cli.invoke --cli ug-document --action writing -- --query "Prepare meeting notes" --file "/nas/meeting.docx" --task minutes
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "mode": "draft",
  "draft": "Weekly report draft: this week the capability catalog was rebuilt.",
  "output_file": "/nas/docs/weekly-report.docx",
  "task": "weekly-report",
  "processing_mode": "single",
  "coverage": {
    "complete": true
  },
  "sources": [
    {
      "file": "/nas/docs/meeting-notes.md"
    }
  ],
  "safety": {
    "write_applied": true
  }
}
~~~

### Knowledge (knowledge)

#### ug-knowledge

Query official knowledge, collect evidence, transcribe audio, and save text.

- full profile sub-expert: `knowledge-agent`

##### answer-official

Query UGREEN/NAS official product knowledge and return the official answer verbatim

- Parameters: query*, string, Original official product question for UGREEN/NAS knowledge; do not rewrite it as a low-level CLI parameter. Schema constraints: {"minLength":1}.
- Effect: read
- Approval: none
- Return highlights: An official product-knowledge answer and available sources
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Example call:

~~~text
cli.invoke --cli ug-knowledge --action answer-official -- --query "How do I enable file sharing on a NAS?"
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "answer": "The NAS supports per-folder share permissions; configure read/write members in Shared Folders.",
  "sources": [
    {
      "title": "Product Guide",
      "ref": "kb://share-permissions"
    }
  ],
  "coverage": {
    "complete": true
  }
}
~~~

##### audio-transcription

Transcribe current attachments or NAS audio, prefer same-name sidecar text, and optionally save to NAS

- Parameters: language*, string, values=zh|en|de|ja|other|unspecified, Required source-audio language decision. Use zh, en, de, ja, or other when the user explicitly states the language spoken in the audio; use unspecified only when no source-audio language is stated. A requested reply, summary, or translation language is not the audio language.; path, string, repeatable, Optional NAS audio file, sidecar transcript file, or directory path; repeat --path for multiple resources. When path is supplied, current attachments are not merged.; save, boolean, Set true only when the user explicitly requests saving the complete transcript to NAS.; save-path, string, Optional explicit NAS save directory or text output file. Use only with --save; never copy the audio source path or invent a path. Schema constraints: {"minLength":1}.; speak-count, integer, minimum=1, maximum=9007199254740991, Maximum speaker count; pass it when the user asks to separate speakers or the recording clearly involves multiple speakers.
- Effect: mixed
- Approval: workflow
- Return highlights: `items[].transcriptText`, `transcriptRef`, `segments`, `sourceKind`, `sourcePath`, coverage, summary, failures, quality, warnings
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Example call:

~~~text
cli.invoke --cli ug-knowledge --action audio-transcription -- --path "/nas/audio/meeting.m4a" --language zh
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "items": [
    {
      "sourcePath": "/nas/audio/meeting.mp3",
      "transcriptText": "Today we discussed three items: schedule, budget, and acceptance.",
      "transcriptRef": "/nas/knowledge/transcripts/meeting.md",
      "segments": [
        {
          "start_ms": 0,
          "end_ms": 3200,
          "text": "Today we discussed three items."
        }
      ],
      "sourceKind": "audio"
    }
  ],
  "coverage": {
    "complete": true
  },
  "summary": "Meeting audio transcription completed",
  "failures": [],
  "quality": {
    "language": "zh-CN",
    "confidence": 0.93
  },
  "warnings": []
}
~~~

##### process-materials

Read and extract supplied materials for knowledge tasks

- Parameters: extension, string, repeatable, Optional supported file-extension filter; use only when the user explicitly limits file types. Schema constraints: {"items.minLength":1}.; path, string, repeatable, Optional real NAS material path; repeat --path for multiple sources. Omit it to use only current attachments.; query*, string, Original user request, including every requested knowledge result and semantic detail; the Action only reads the supplied materials. Schema constraints: {"minLength":1}.
- Effect: read
- Approval: none
- Return highlights: extractionStatus, content, coverage and warnings; coverage.modelContentComplete is independent of extractionStatus and does not indicate index readiness.
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Example call:

~~~text
cli.invoke --cli ug-knowledge --action process-materials -- --query "Summarize project risks" --path "/nas/project" --extension pdf
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "extractionStatus": "completed",
  "content": "Main content: project scope, milestones, and risks.",
  "coverage": {
    "modelContentComplete": true,
    "indexReady": false
  },
  "warnings": [
    "Knowledge index is not built yet"
  ]
}
~~~

##### save-text

Save to NAS

- Parameters: content, string, Markdown or plain text to save; use for shorter current-turn knowledge results. Mutually exclusive with --content-ref.; content-ref, string, repeatable, Server-side text reference returned by a knowledge Action. Repeat --content-ref to save multiple transcripts in one batch; a single reference saves one file. Mutually exclusive with --content. Schema constraints: {"items.minLength":1,"minItems":1,"maxItems":80}.; filename-hint, string, Optional filename prefix; the Action sanitizes it and appends a timestamp. Schema constraints: {"minLength":1}.; path, string, Optional save target. Pass it only when the user gives a real NAS directory or a .md/.markdown/.txt file; otherwise the Action asks for a directory. Do not pass source audio, PDFs, documents, /attachments, /context, or guessed paths. Schema constraints: {"minLength":1}.
- Effect: state-change
- Approval: workflow
- Return highlights: Single source: verified, outputFile, contentBytes and safety after write/read-back verification. Multiple sources: quality, outputFiles and failures; report partial completion. Not an index-ready signal.
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Example call:

~~~text
cli.invoke --cli ug-knowledge --action save-text -- --content "# Meeting Notes" --filename-hint "Meeting Notes"
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "verified": true,
  "outputFile": "/nas/knowledge/notes/2026-11-05.md",
  "contentBytes": 1024,
  "safety": {
    "write_applied": true,
    "source_count": 1
  }
}
~~~

### Album (album)

#### ug-photo

Search photos and albums, and create or organize albums.

- full profile sub-expert: `photo-agent`

##### album-detail

Fetch photo album detail by real album UUID

- Parameters: album-uuid, string, Album UUID; must come from an album list or be explicitly provided by the user.; get-type, string, values=basic|full|figure-list, Detail type. Use basic to display an album. Use full to view a condition or baby album's complete config (this expert cannot edit albums). Use figure-list for a baby album's linked figures.; raw, boolean, Emit the full protojson into data.raw.
- Effect: read
- Approval: none
- Return highlights: Album details or a list of people in the album
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Example call:

~~~text
cli.invoke --cli ug-photo --action album-detail -- --album-uuid "album_uuid" --get-type full
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "scene": "photo_album_list",
  "data": {
    "album_uuid": "album_01",
    "album_name": "Seaside Trip",
    "album_type": 1,
    "total": 48
  }
}
~~~

##### albums

List photo albums with typed filters

- Parameters: album-perm, integer, minimum=-9007199254740991, maximum=9007199254740991, Album permission bitmask: view=1 download=2 upload=4 manage=8 all=15.; album-select, string, values=all|my|shared, Album scope: all/my/shared.; album-type, string, repeatable, values=regular|condition|baby|folder|face|location|pet|object|custom|city, Album type; repeatable: regular/condition/baby/folder/face/location/pet/object/custom/city.; asc, boolean, Sort ascending.; keyword, string, Album keyword.; page, integer, minimum=1, maximum=9007199254740991, Page number, starting at 1.; page-size, integer, minimum=-9007199254740991, maximum=1000, Items per page, max 1000.; raw, boolean, Emit the full protojson into data.raw.; share-select, string, repeatable, values=private|shared-by-me|shared-with-me, Share state; repeatable: private/shared-by-me/shared-with-me.; sort-by, string, values=photo-count|upload-time|name|create-time, Sort field: photo-count/upload-time/name/create-time.
- Effect: read
- Approval: none
- Return highlights: Album list with projected id, title, albumType, and total.
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Example call:

~~~text
cli.invoke --cli ug-photo --action albums -- --keyword "Travel" --album-select all
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "scene": "photo_album_list",
  "data": {
    "items": [
      {
        "album_uuid": "album_01",
        "album_name": "Seaside Trip",
        "album_type": 1,
        "total": 48
      }
    ],
    "total": 1
  }
}
~~~

##### create-album

Create a regular album, optionally auto-selecting photos by a search query; requires approval before the real media-library write query/add-item/source-ref are mutually exclusive; references must come from actual results.

- Parameters: add-item, string, repeatable, A small set of picture IDs the user named explicitly; repeatable. Search results must use source-ref. Mutually exclusive with source-ref.; album-name*, string, Album name. Schema constraints: {"minLength":1}.; query, string, Composite condition used only to select members; it preserves requested time, location, person, and visible-content semantics while removing only the create action and a separately supplied album name, and never determines the target type. The tool searches internally and freezes the first 1000 real picture IDs in remote order. Mutually exclusive with add-item; cannot be used with custom=Smart classification. Schema constraints: {"minLength":1}.; source-ref, string, The resultRef returned by the previous search-picture or search-screen call. Create the album from it instead of copying add-item IDs. After filtering, use the latest filtered resultRef. Schema constraints: {"pattern":"^photo_set_[a-f0-9]{32}$"}.; sub-type, string, values=default|temporary, Regular-album subtype: default/temporary.
- Effect: state-change
- Approval: workflow
- Return highlights: Actual creation status such as created/blocked and available album id; blocked does not mean created.
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Example call:

~~~text
cli.invoke --cli ug-photo --action create-album -- --album-name "Pet Album" --query "Cats photographed during last year's National Day holiday"
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "scene": "photo_create_album",
  "data": {
    "album_uuid": "album_02",
    "album_name": "Travel Album",
    "album_type": 1,
    "total": 20
  }
}
~~~

##### create-album-anniversary

Create an anniversary album: requires a yearly/monthly periodic rule or an explicit anniversary range, and can add every condition-album filter; requires approval before the real media-library write Provide a recurrence or a complete time range.

- Parameters: album-name*, string, Album name. Schema constraints: {"minLength":1}.; aperture, string, repeatable, Aperture condition; repeatable.; camera-model, string, repeatable, Camera model; repeatable.; commemorate-day, string, repeatable, Day(s) (1-31, as strings) of the periodic commemorate rule; repeatable.; commemorate-method, string, values=year|month, How the periodic commemorate rule repeats: year (fixed month/day every year) or month (fixed day every month); pairs with commemorate-day/commemorate-month.; commemorate-month, integer, minimum=1, maximum=12, Month (1-12) of the periodic commemorate rule; commonly used with method=year.; commemorate-range, boolean, Whether an explicit time-range condition is attached; when true, start-time and end-time are both required.; dir, string, repeatable, Condition-album path scope; repeatable: storage-type or storage-type:folder-id:path.; end-time, string, End date of the explicit anniversary range, valid only when commemorate-range=true, YYYY-MM-DD; converted to the remote timestamp by code, no need to compute it yourself. Schema constraints: {"pattern":"^\\d{4}-\\d{2}-\\d{2}$"}.; exposure, string, repeatable, Exposure-time condition, e.g. 15-30s; repeatable.; file-name-contains, string, repeatable, File name contains; repeatable.; file-type, string, repeatable, values=image|video|folder|oexe, Condition-filter file type; repeatable: image/video/folder/oexe.; focal, string, repeatable, Focal-length condition, e.g. <22mm; repeatable.; iso, string, repeatable, ISO condition; repeatable.; lens-model, string, repeatable, Lens model; repeatable.; location, string, repeatable, Condition-album location filter. Each item is an address the model generates first (for example "Shenzhen" or "Longhua District, Shenzhen, Guangdong"), then fuzzy-matched against remote addresses; the user chooses when multiple addresses match.; object-name, string, repeatable, Object-name condition; repeatable. The action queries the real object catalog and asks the user when there is no unique exact match.; object-uuid, string, repeatable, Real object-album UUID condition; repeatable. Do not guess or invent values.; ocr-contains, string, repeatable, Scene/OCR text contains; repeatable.; person-name, string, repeatable, Person name, such as Xiaoming or Mom. Cats, dogs, and other pets must use pet-name, not this field. Repeatable.; person-uuid, string, repeatable, Person album UUID; people only, never cats, dogs, or other pets. Repeatable.; pet-name, string, repeatable, Pet name, such as a cat or dog called Mimi. People must use person-name, not this field. Repeatable.; pet-uuid, string, repeatable, Pet album UUID; animals only, never people. Repeatable.; start-time, string, Start date of the explicit anniversary range, valid only when commemorate-range=true, YYYY-MM-DD; converted to the remote timestamp by code, no need to compute it yourself. Schema constraints: {"pattern":"^\\d{4}-\\d{2}-\\d{2}$"}.
- Effect: state-change
- Approval: workflow
- Return highlights: A real anniversary-album UUID and validated date conditions
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Example call:

~~~text
cli.invoke --cli ug-photo --action create-album-anniversary -- --album-name "Wedding Anniversary" --commemorate-method year --commemorate-month 5 --commemorate-day 20
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "scene": "photo_create_album",
  "data": {
    "album_uuid": "album_03",
    "album_name": "Anniversary",
    "album_type": 5,
    "total": 36,
    "conditions": {
      "dates": [
        "2024-06-01"
      ]
    }
  }
}
~~~

##### create-album-baby

Create a baby album that keeps baby-specific metadata; requires approval before the real media-library write

- Parameters: add-item, string, repeatable, A small set of picture IDs the user named explicitly; repeatable. Search results must use source-ref. Mutually exclusive with source-ref and query.; album-name*, string, Album name. Schema constraints: {"minLength":1}.; baby-name, string, Baby name for a baby album.; birthday, string, Birthday, YYYY-MM-DD such as 2021-12-01; converted to the remote timestamp by code, no need to compute it yourself. Schema constraints: {"pattern":"^\\d{4}-\\d{2}-\\d{2}$"}.; blood-type, string, values=unset|A|B|O|AB|other, Blood type: unset/A/B/O/AB/other.; figure-uuid, string, repeatable, Person-relationship UUID for a baby album; repeatable.; gender, string, values=male|female|unset, Gender, exactly one of unset/female/male: male for a boy, female for a girl; omit the field when unknown (same as unset). Localized words, 1/2 or any other value are rejected.; height, number, Height in cm.; person-name, string, repeatable, Person names resolved locally, in order, to real figure UUIDs; repeatable and not sent to the remote create-album command.; query, string, Photo search condition used only when no baby/person name is specified and the user chooses photo-search creation.; source-ref, string, The resultRef returned by the previous search-picture or search-screen call. Use it as the initial members instead of copying add-item IDs. Schema constraints: {"pattern":"^photo_set_[a-f0-9]{32}$"}.; weight, number, Weight in kg.
- Effect: state-change
- Approval: workflow
- Return highlights: A real baby-album UUID and final person-binding information
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Example call:

~~~text
cli.invoke --cli ug-photo --action create-album-baby -- --album-name "Baby album" --baby-name "Jamie" --person-name "Jamie" --birthday "2021-12-01" --gender male
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "scene": "photo_create_album",
  "data": {
    "album_uuid": "album_04",
    "album_name": "Baby Growth",
    "album_type": 3,
    "total": 60,
    "figure_bindings": [
      {
        "figure_id": "face_02",
        "name": "Baby"
      }
    ]
  }
}
~~~

##### create-album-condition

Create a condition album that continually includes new photos by supported rules; requires approval before the real media-library write Time bounds must be paired, and a valid rule is required.

- Parameters: album-name*, string, Album name. Schema constraints: {"minLength":1}.; aperture, string, repeatable, Aperture condition; repeatable.; camera-model, string, repeatable, Camera model; repeatable.; dir, string, repeatable, Condition-album path scope; repeatable: storage-type or storage-type:folder-id:path.; end-time, string, End date of the condition album's absolute time-range rule, YYYY-MM-DD; provided together with start-time, converted to the remote timestamp by code, no need to compute it yourself. Schema constraints: {"pattern":"^\\d{4}-\\d{2}-\\d{2}$"}.; exposure, string, repeatable, Exposure-time condition, e.g. 15-30s; repeatable.; file-name-contains, string, repeatable, File name contains; repeatable.; file-type, string, repeatable, values=image|video|folder|oexe, Condition-filter file type; repeatable: image/video/folder/oexe.; focal, string, repeatable, Focal-length condition, e.g. <22mm; repeatable.; iso, string, repeatable, ISO condition; repeatable.; lens-model, string, repeatable, Lens model; repeatable.; location, string, repeatable, Condition-album location filter. Each item is an address the model generates first (for example "Shenzhen" or "Longhua District, Shenzhen, Guangdong"), then fuzzy-matched against remote addresses; the user chooses when multiple addresses match.; object-name, string, repeatable, Object-name condition; repeatable. The action queries the real object catalog and asks the user when there is no unique exact match.; object-uuid, string, repeatable, Real object-album UUID condition; repeatable. Do not guess or invent values.; ocr-contains, string, repeatable, Scene/OCR text contains; repeatable.; person-name, string, repeatable, Person name, such as Xiaoming or Mom. Cats, dogs, and other pets must use pet-name, not this field. Repeatable.; person-uuid, string, repeatable, Person album UUID; people only, never cats, dogs, or other pets. Repeatable.; pet-name, string, repeatable, Pet name, such as a cat or dog called Mimi. People must use person-name, not this field. Repeatable.; pet-uuid, string, repeatable, Pet album UUID; animals only, never people. Repeatable.; start-time, string, Start date of the condition album's absolute time-range rule, YYYY-MM-DD; provided together with end-time, converted to the remote timestamp by code, no need to compute it yourself. Schema constraints: {"pattern":"^\\d{4}-\\d{2}-\\d{2}$"}.
- Effect: state-change
- Approval: workflow
- Return highlights: A real conditional-album UUID and validated conditions
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Example call:

~~~text
cli.invoke --cli ug-photo --action create-album-condition -- --album-name "Travel Photos" --camera-model "X-T5"
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "scene": "photo_create_album",
  "data": {
    "album_uuid": "album_05",
    "album_name": "Seaside Photos",
    "album_type": 6,
    "total": 20,
    "conditions": {
      "keyword": "seaside"
    }
  }
}
~~~

##### create-album-custom

Create a Smart classification album that auto-recognizes and classifies by album name; requires approval before the real media-library write

- Parameters: album-name*, string, Album name. Schema constraints: {"minLength":1}.
- Effect: state-change
- Approval: workflow
- Return highlights: Smart classification album creation result; not a promise to create an empty custom album.
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Example call:

~~~text
cli.invoke --cli ug-photo --action create-album-custom -- --album-name "Camping"
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "scene": "photo_create_album",
  "data": {
    "album_uuid": "album_06",
    "album_name": "Custom Album",
    "album_type": 2,
    "total": 0
  }
}
~~~

##### figure-albums

List figure (person) albums

- Parameters: album-name, string, Fuzzy search on person-album name.; album-uuid, string, Exact match on person-album UUID.; asc, boolean, Sort ascending.; page, integer, minimum=1, maximum=9007199254740991, Page number, starting at 1.; page-size, integer, minimum=-9007199254740991, maximum=1000, Items per page, max 1000.; raw, boolean, Emit the full protojson into data.raw.; show-hidden, boolean, Show hidden person albums.; show-name, string, values=all|named|unnamed, Naming filter: all/named/unnamed.; sort-by, string, values=photo-count|upload-time|name|create-time, Sort field: photo-count/upload-time/name/create-time.
- Effect: read
- Approval: none
- Return highlights: Person or face albums and their UUIDs
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Example call:

~~~text
cli.invoke --cli ug-photo --action figure-albums -- --show-name named --page 1
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "scene": "photo_album_list",
  "data": {
    "items": [
      {
        "uuid": "figure_album_01",
        "name": "Zhang San",
        "name_en": "Zhang San",
        "album_type": 10,
        "total": 36
      }
    ],
    "total": 1
  }
}
~~~

##### health

Check ug-photo-cli service health

- Parameters: domain, string, Service domain to check.
- Effect: read
- Approval: none
- Return highlights: Photo CLI health status
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Example call:

~~~text
cli.invoke --cli ug-photo --action health -- --domain photo
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "services": [
    {
      "domain": "photo",
      "endpoint": "http://photo-service:8080",
      "status": "ok"
    }
  ]
}
~~~

##### meta

Fetch photo shoot metadata by real host file path, with local exiftool fallback when the index lacks EXIF data

- Parameters: path, string, repeatable, Image path; repeatable. Uploaded attachments may provide it automatically, and non-image files are skipped.; raw, boolean, Emit the full protojson into data.raw.
- Effect: read
- Approval: none
- Return highlights: EXIF or media metadata plus failed or skipped items
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Example call:

~~~text
cli.invoke --cli ug-photo --action meta -- --path "/nas/photo.jpg"
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "kind": "meta",
  "items": [
    {
      "path": "/nas/photo/2026/seaside-2026.jpg",
      "create_timestamp": 1793404800000,
      "width": 4032,
      "height": 3024,
      "camera_model": "iPhone 15",
      "lens_model": "Main Camera",
      "exposure": "1/120",
      "aperture": "f/1.8"
    }
  ],
  "total": 1
}
~~~

##### object-albums

List object or pet albums

- Parameters: album-name, string, Fuzzy search on object-recognition album name.; album-uuid, string, Exact match on object-recognition album UUID.; page, integer, minimum=1, maximum=9007199254740991, Page number, starting at 1.; page-size, integer, minimum=-9007199254740991, maximum=1000, Items per page, max 1000.; sort-by, string, values=photo-count|upload-time|name|create-time, Sort field: photo-count/upload-time/name/create-time.
- Effect: read
- Approval: none
- Return highlights: Object albums and their UUIDs
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Example call:

~~~text
cli.invoke --cli ug-photo --action object-albums -- --album-name "Pets"
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "scene": "photo_album_list",
  "data": {
    "items": [
      {
        "uuid": "object_album_01",
        "name": "Cat",
        "name_en": "Cat",
        "album_type": 11,
        "total": 18
      }
    ],
    "total": 1
  }
}
~~~

##### search-classify

Typed SearchClassify search by keyword

- Parameters: category, string, values=figure-pet|file-image-recognition, Category: figure-pet/file-image-recognition.; keyword, string, Search keyword.; page, integer, minimum=1, maximum=9007199254740991, Page number, starting at 1.; page-size, integer, minimum=-9007199254740991, maximum=1000, Items per page, max 1000.; raw, boolean, Emit the full protojson into data.raw.
- Effect: read
- Approval: none
- Return highlights: Person, pet, or image-recognition classification candidates
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Example call:

~~~text
cli.invoke --cli ug-photo --action search-classify -- --keyword "Buddy" --category figure-pet
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "items": [
    {
      "uuid": "class_01",
      "name": "Pet",
      "album_type": 12,
      "total": 18
    }
  ],
  "total": 1
}
~~~

##### search-hint

Search photo hint candidates by keyword

- Parameters: cover-total, integer, minimum=0, maximum=9007199254740991, Number of covers to return per suggestion.; keyword, string, Search keyword used to fetch suggestions.; page, integer, minimum=1, maximum=9007199254740991, Page number, starting at 1.; page-size, integer, minimum=-9007199254740991, maximum=9007199254740991, Per-category suggestion count limit.; raw, boolean, Emit the full protojson into data.raw.; record, boolean, Whether to record this search.
- Effect: read
- Approval: none
- Return highlights: Search suggestions and completion candidates
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Example call:

~~~text
cli.invoke --cli ug-photo --action search-hint -- --keyword "Shenzhen"
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "scene": "photo_album_list",
  "data": {
    "keyword": "seaside",
    "items": [
      {
        "uuid": "hint_01",
        "name": "Seaside",
        "category": 1,
        "album_type": 1,
        "total": 20
      }
    ],
    "total": 1
  }
}
~~~

##### search-picture

Search photos by structured filters: date range, file type, filename text

- Parameters: ai-object-index, string, repeatable, AI index filter; repeatable as category:index-id[:common-type].; ai-object-name, string, repeatable, AI category album name filter; repeatable as category:name[:common-type].; ai-object-uuid, string, repeatable, AI category album UUID filter; repeatable as category:album-uuid[:common-type].; album-name, string, repeatable, Album name filter; repeatable; must be paired with album-type.; album-type, string, repeatable, Type for the album-name filter; repeatable; one value applies to every album-name.; album-uuid, string, repeatable, Album UUID filter; repeatable.; aperture, string, repeatable, Aperture filter; repeatable.; asc, boolean, Whether to sort in ascending order.; camera-model, string, repeatable, Camera model filter; repeatable.; dir, string, repeatable, Path scope; repeatable as storage-type or storage-type:folder-id:path.; end-time, string, End capture time as Unix seconds, YYYY-MM-DD, or RFC3339; same rule as start-time.; exposure, string, repeatable, Exposure filter; repeatable.; figure-pet-method, string, values=or|and, How person and pet conditions combine: or means either, and means both.; file-name-contains, string, repeatable, File name contains; repeatable.; file-type, string, repeatable, values=all|image|video|gif|live, File type filter; repeatable: all/image/video/gif/live.; focal, string, repeatable, Focal length filter; repeatable.; iso, string, repeatable, ISO filter; repeatable.; lens-model, string, repeatable, Lens model filter; repeatable.; limit, integer, minimum=1, maximum=10000, Pass only when the user asked for a specific number of photos. Omit it otherwise and return every match.; location, string, repeatable, Location filter. Each item is an address the model generates first (for example "Shenzhen" or "Longhua District, Shenzhen, Guangdong"), then fuzzy-matched against remote addresses; the user chooses when multiple addresses match.; ocr-contains, string, repeatable, OCR content contains; repeatable.; person-name, string, repeatable, Person name, such as Xiaoming or Mom. Cats, dogs, and other pets must use pet-name, not this field. Repeatable.; person-uuid, string, repeatable, Person album UUID; people only, never cats, dogs, or other pets. Repeatable.; pet-name, string, repeatable, Pet name, such as a cat or dog called Mimi. People must use person-name, not this field. Repeatable.; pet-uuid, string, repeatable, Pet album UUID; animals only, never people. Repeatable.; range-personal, boolean, Restrict to the personal range.; range-share, boolean, Restrict to the shared range.; sort-by, string, values=photo-count|upload-time|name|create-time, Sort field; one of photo-count/upload-time/name/create-time.; start-time, string, Start capture time as Unix seconds, YYYY-MM-DD, or RFC3339; fill only when the user's original message also contains the same four-digit year or YYYY-MM-DD.; total-judge, boolean, Whether to return the total count of matching items.
- Effect: read
- Approval: none
- Return highlights: Search criteria, resultRef, a preview of the first 20 photos, matched total, and capture-time span; create albums from resultRef.
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Example call:

~~~text
cli.invoke --cli ug-photo --action search-picture -- --person-name "Alex" --start-time "2026-01-01"
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "scene": "photo_list",
  "data": {
    "keyword": "seaside",
    "items": [
      {
        "picture_id": 10001,
        "file_name": "seaside-2026.jpg",
        "file_path": "/nas/photo/2026/seaside-2026.jpg",
        "create_time_utc": 1793404800000,
        "upload_time": 1793491200000
      }
    ],
    "total": 20,
    "early_time": 1793404800000,
    "latest_time": 1793491200000
  }
}
~~~

##### search-screen

Search photos by recognized picture content (SearchScreen) with a single keyword that may include time, place, people and scene, such as "beach last year"

- Parameters: aperture, string, repeatable, Aperture filter; repeatable.; asc, boolean, Whether to sort in ascending order.; camera-model, string, repeatable, Camera model filter; repeatable.; end-time, string, End of the requested date range, compared with the required time-field. Use only when the user gave a year or full date. Schema constraints: {"minLength":1}.; exposure, string, repeatable, Exposure filter; repeatable.; file-type, string, repeatable, values=all|image|video|gif|live, File type filter; repeatable: all/image/video/gif/live.; focal, string, repeatable, Focal length filter; repeatable.; iso, string, repeatable, ISO filter; repeatable.; keyword, string, Search text matched against recognized picture content. Time, place, people, pets and scenes all go into this single field instead of separate structured parameters, for example "beach last year", "the cat last month", "night views in Shenzhen" or "invoice". When the user's original message lacks a four-digit year or YYYY-MM-DD, use only this field; do not also pass start-time/end-time. Schema constraints: {"pattern":"\\S"}.; lens-model, string, repeatable, Lens model filter; repeatable.; limit, integer, minimum=1, maximum=10000, Pass only when the user asked for a specific number of photos. Omit it otherwise and return every match.; range-personal, boolean, Restrict to the personal range.; range-share, boolean, Restrict to the shared range.; sort-by, string, values=photo-count|upload-time|name|create-time, Set only when the user requests sorting. Newest capture time first uses create-time (omit asc); use upload-time only for upload-time ordering. Sorting is independent of the time-field date filter: filtering by upload time does not change a requested capture-time order. Other values: photo-count/name.; start-time, string, Start of the requested date range, compared with the required time-field. Use only when the user gave a year or full date. Schema constraints: {"minLength":1}.; storage-type, string, values=personal|shared|personal-shared|all, Storage type; one of personal/shared/personal-shared/all.; time-field, string, values=create-time|upload-time, Required with a date range: create-time compares capture time; upload-time compares upload/import time. Independent of sort-by.
- Effect: read
- Approval: none
- Return highlights: Search criteria, resultRef, a preview of the first 20 photos, matched total, and capture-time span; create albums from resultRef.
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Example call:

~~~text
cli.invoke --cli ug-photo --action search-screen -- --keyword "Snowy landscape"
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "scene": "photo_list",
  "data": {
    "keyword": "seaside",
    "items": [
      {
        "picture_id": 10001,
        "file_name": "seaside-2026.jpg",
        "file_path": "/nas/photo/2026/seaside-2026.jpg",
        "create_time_utc": 1793404800000,
        "upload_time": 1793491200000
      }
    ],
    "total": 20,
    "early_time": 1793404800000,
    "latest_time": 1793491200000
  }
}
~~~

##### timeline

Create year/month timeline folders and submit batch copy or move tasks for matching photos to the photo service

- Parameters: ai-object-index, string, repeatable, AI index filter; repeatable as category:index-id[:common-type].; ai-object-name, string, repeatable, AI category album name filter; repeatable as category:name[:common-type].; ai-object-uuid, string, repeatable, AI category album UUID filter; repeatable as category:album-uuid[:common-type].; album-name, string, repeatable, Album name filter; repeatable; must be paired with album-type.; album-type, string, repeatable, Type for the album-name filter; repeatable; one value applies to every album-name.; album-uuid, string, repeatable, Album UUID filter; repeatable.; aperture, string, repeatable, Aperture filter; repeatable.; camera-model, string, repeatable, Camera model filter; repeatable.; dir, string, repeatable, Path scope; repeatable as storage-type or storage-type:folder-id:path.; end-time, string, End capture time as Unix seconds, YYYY-MM-DD, or RFC3339; same rule as start-time.; exposure, string, repeatable, Exposure filter; repeatable.; figure-name, string, repeatable, Person name, such as Xiaoming or Mom. Cats, dogs, and other pets must use pet-name, not this field. Repeatable.; figure-pet-method, string, values=or|and, How person and pet conditions combine: or means either, and means both.; figure-uuid, string, repeatable, Person album UUID; people only, never cats, dogs, or other pets. Repeatable.; file-name-contains, string, repeatable, File name contains; repeatable.; file-type, string, repeatable, values=all|image|video|gif|live, File type filter; repeatable: all/image/video/gif/live.; focal, string, repeatable, Focal length filter; repeatable.; group-by, string, values=month|year, `group-by`=`month|year`.; iso, string, repeatable, ISO filter; repeatable.; lens-model, string, repeatable, Lens model filter; repeatable.; location, string, repeatable, Location filter. Each item is an address the model generates first (for example "Shenzhen" or "Longhua District, Shenzhen, Guangdong"), then fuzzy-matched against remote addresses; the user chooses when multiple addresses match.; ocr-contains, string, repeatable, OCR content contains; repeatable.; pet-name, string, repeatable, Pet name, such as a cat or dog called Mimi. People must use person-name, not this field. Repeatable.; pet-uuid, string, repeatable, Pet album UUID; animals only, never people. Repeatable.; start-time, string, Start capture time as Unix seconds, YYYY-MM-DD, or RFC3339; fill only when the user's original message also contains the same four-digit year or YYYY-MM-DD.
- Effect: state-change
- Approval: workflow
- Return highlights: `status=completed|submitted|partial|blocked`, bucket groups, folder IDs, submitted and failed counts, and errors
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data explicitly confirms completion; pending approval, rejection, or failure is not completion.

Example call:

~~~text
cli.invoke --cli ug-photo --action timeline -- --group-by month --start-time "2026-01-01" --end-time "2026-12-31"
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "scene": "photo_album_list",
  "data": {
    "status": "completed",
    "total": 120,
    "submitted_count": 120,
    "failed_count": 0,
    "items": [
      {
        "bucket": "2024-06",
        "folderId": 123,
        "plannedCount": 60,
        "submittedCount": 60,
        "status": "submitted"
      }
    ]
  }
}
~~~

##### timeline-summary

Summarize photos into year/month buckets read-only: per-bucket count, capture time range, and sample photos; creates no folders and moves no files

- Parameters: ai-object-index, string, repeatable, AI index filter; repeatable as category:index-id[:common-type].; ai-object-name, string, repeatable, AI category album name filter; repeatable as category:name[:common-type].; ai-object-uuid, string, repeatable, AI category album UUID filter; repeatable as category:album-uuid[:common-type].; album-name, string, repeatable, Album name filter; repeatable; must be paired with album-type.; album-type, string, repeatable, Type for the album-name filter; repeatable; one value applies to every album-name.; album-uuid, string, repeatable, Album UUID filter; repeatable.; aperture, string, repeatable, Aperture filter; repeatable.; camera-model, string, repeatable, Camera model filter; repeatable.; dir, string, repeatable, Path scope; repeatable as storage-type or storage-type:folder-id:path.; end-time, string, End capture time as Unix seconds, YYYY-MM-DD, or RFC3339; same rule as start-time.; exposure, string, repeatable, Exposure filter; repeatable.; figure-name, string, repeatable, Person name, such as Xiaoming or Mom. Cats, dogs, and other pets must use pet-name, not this field. Repeatable.; figure-pet-method, string, values=or|and, How person and pet conditions combine: or means either, and means both.; figure-uuid, string, repeatable, Person album UUID; people only, never cats, dogs, or other pets. Repeatable.; file-name-contains, string, repeatable, File name contains; repeatable.; file-type, string, repeatable, values=all|image|video|gif|live, File type filter; repeatable: all/image/video/gif/live.; focal, string, repeatable, Focal length filter; repeatable.; group-by, string, values=month|year, Group by month or year.; iso, string, repeatable, ISO filter; repeatable.; lens-model, string, repeatable, Lens model filter; repeatable.; location, string, repeatable, Location filter. Each item is an address the model generates first (for example "Shenzhen" or "Longhua District, Shenzhen, Guangdong"), then fuzzy-matched against remote addresses; the user chooses when multiple addresses match.; ocr-contains, string, repeatable, OCR content contains; repeatable.; pet-name, string, repeatable, Pet name, such as a cat or dog called Mimi. People must use person-name, not this field. Repeatable.; pet-uuid, string, repeatable, Pet album UUID; animals only, never people. Repeatable.; sample-size, integer, minimum=0, maximum=20, Number of sample photos returned per bucket, 0 to 20; defaults to 5.; start-time, string, Start capture time as Unix seconds, YYYY-MM-DD, or RFC3339; fill only when the user's original message also contains the same four-digit year or YYYY-MM-DD.
- Effect: read
- Approval: none
- Return highlights: Read-only year/month buckets with counts, time ranges and sample photos
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: Verify the actual business result; a request ID, pending approval or partial result is not full completion.

Example call:

~~~text
cli.invoke --cli ug-photo --action timeline-summary -- --group-by month --start-time "2026-01-01" --end-time "2026-12-31"
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "scene": "photo_list",
  "data": {
    "kind": "timeline_summary",
    "group_by": "month",
    "total": 128,
    "undated_count": 2,
    "buckets": [
      {
        "bucket": "2024-06",
        "count": 60,
        "early_time": 1793404800000,
        "latest_time": 1793491200000,
        "items": [
          {
            "picture_id": 10001,
            "file_name": "seaside-2026.jpg",
            "file_path": "/nas/photo/2026/seaside-2026.jpg",
            "create_time_utc": 1793404800000,
            "upload_time": 1793491200000
          }
        ]
      }
    ],
    "items": [
      {
        "picture_id": 10001,
        "file_name": "seaside-2026.jpg",
        "file_path": "/nas/photo/2026/seaside-2026.jpg",
        "create_time_utc": 1793404800000,
        "upload_time": 1793491200000
      }
    ]
  }
}
~~~

##### vision-ocr

Run vision OCR on real host paths

- Parameters: path, string, The absolute image path the user explicitly gave in the message (single); uploaded attachments need not be provided and are used automatically. Non-image files are skipped.
- Effect: read
- Approval: none
- Return highlights: Compact OCR text result, not the full raw response.
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Example call:

~~~text
cli.invoke --cli ug-photo --action vision-ocr -- --path "/nas/photo.jpg"
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "response": {
    "message": "OCR completed: 1 succeeded, 0 failed",
    "ocr_results": [
      {
        "source_ref": "receipt.jpg:image",
        "count": 3,
        "text": "Sample OCR text"
      }
    ]
  }
}
~~~

##### vision-vlm

Run vision VLM (visual QA) on real host image paths

- Parameters: max-tokens, number, `max-tokens`; model, string, `model`; path, string, The absolute image path the user explicitly gave in the message (single); uploaded attachments need not be provided and are used automatically. Non-image files are skipped.; prompt, string, `prompt`; temperature, number, `temperature`; top-p, number, `top-p`.
- Effect: read
- Approval: none
- Return highlights: Compact visual-understanding text result, not the full raw response.
- Permissions: Unknown
- Prerequisites: Unknown
- Error codes: Unknown
- Stability: unknown
- Completion evidence: The public result envelope has ok=true and data contains the real result described above.

Example call:

~~~text
cli.invoke --cli ug-photo --action vision-vlm -- --path "/nas/photo.jpg" --prompt "What is in this image?"
~~~

Example output (synthetic illustration, not a real device response):

~~~json
{
  "response": {
    "message": "VLM completed: 1 succeeded, 0 failed",
    "files": [
      {
        "file": "receipt.jpg",
        "images": [
          {
            "source_ref": "receipt.jpg:image",
            "response": "Sample vision result"
          }
        ]
      }
    ]
  }
}
~~~
