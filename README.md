# Live Photo Pairing Check (Alfred workflow)

Check whether a still image (HEIC/JPG) and a movie (MOV) will pair as one
Apple Live Photo, right from Alfred. The workflow reads the Apple content
identifier from both files locally — XMP `ContentIdentifier` in the still and
`com.apple.quicktime.content.identifier` in the movie — and reports whether
they match. No network access; nothing leaves your Mac.

## Install
Download `Live-Photo-Pairing-Check.alfredworkflow` from Releases and
double-click it (Alfred Powerpack required for workflows).

## Use
Type `livephoto`, then the two file paths (drag the files into Alfred or
paste paths):

    livephoto ~/Desktop/IMG_0001.HEIC ~/Desktop/IMG_0001.MOV

- Enter copies the result (matching identifier or both identifiers).
- Cmd+Enter opens the free in-browser converter at
  https://livephotopro.com/video-to-live-photo — conversion is local in the
  browser, files are not uploaded.

Note: a single static photo cannot be turned into a playing Live Photo; you
need a video or the original paired movie.

Made by Jimmy (livephotopro.com). MIT license.
