# Builds Visual Player for Fedora and Nobara.
#
# Don't run rpmbuild on this directly; use tools/build-rpm.sh, which
# prepares the source archive rpmbuild needs first.

Name:           visual-player
Version:        0.6.14
Release:        1%{?dist}
Summary:        Media player for HDR video and Dolby Atmos audio, built on mpv

License:        MIT
URL:            https://github.com/kchimbodza/visualplayer
Source0:        %{name}-%{version}.tar.gz

# Visual Player is scripts and settings, so one package works on every
# processor type.
BuildArch:      noarch

BuildRequires:  make
BuildRequires:  desktop-file-utils
Requires:       mpv >= 0.41
Requires:       hicolor-icon-theme
# pw-dump, for detecting outputs, and pactl, for switching the system's
# output.
Requires:       pipewire-utils
Requires:       pulseaudio-utils
# zenity, for "click to browse" on the idle screen. Without it, Visual
# Player suggests Open With in Files instead.
Recommends:     zenity

%description
Visual Player is a media player built on mpv. It outputs true HDR on
screens that support it, tone maps beautifully on screens that don't,
passes Dolby Atmos and DTS:X through to receivers, and always shows
plainly how your media is being played.

%prep
%autosetup

%build
# Nothing to build: Visual Player is scripts and settings.

%install
%make_install PREFIX=%{_prefix}

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{name}.desktop

%files
%license LICENSE licenses/tabler-icons.txt licenses/inter.txt
%doc README.md
%{_bindir}/visualplayer
%{_datadir}/%{name}/
%{_datadir}/applications/%{name}.desktop
%{_datadir}/icons/hicolor/scalable/apps/%{name}.svg

%changelog
* Thu Dec 24 2026 myviewsontech - 0.6.14-1
- Use the other graphics chip when the NVIDIA card is short of memory,
  instead of flickering

* Sun Sep 27 2026 myviewsontech - 0.6.13-1
- Opening a video while Visual Player is open plays it in the same
  window, instead of opening another

* Sun Sep 27 2026 myviewsontech - 0.6.12-1
- DTS:X is named like Dolby Atmos, as "DTS:X 7.1" on the audio chip, and
  as a "DTS:X" badge before "DTS-HD MA 7.1", with an "IMAX Enhanced"
  badge for its version of DTS:X
- Passthrough format chips in Dolby-first order

* Sun Sep 27 2026 myviewsontech - 0.6.11-1
- A more compact output popup: a card for the output in use, with its
  passthrough switch and formats, then the other outputs
- Rename an output in place, by clicking its name

* Sun Sep 27 2026 myviewsontech - 0.6.10-1
- Settings are always saved in ~/.config/visual-player/, rather than in
  whatever folder Visual Player was started from, so choices like an
  output's name stick

* Sun Sep 27 2026 myviewsontech - 0.6.9-1
- Passthrough works without setting up: it starts on for devices that
  list Dolby formats, passing Dolby through for Atmos and decoding DTS,
  which many soundbars can't decode

* Sun Sep 27 2026 myviewsontech - 0.6.8-1
- Screens and receivers are recognized on Intel sound hardware too, like
  the Framework 13's, so their names and passthrough formats are found

* Sat Sep 26 2026 myviewsontech - 0.6.7-1
- Rename an output in the output popup, like a soundbar behind an HDMI
  extractor that passes on the monitor's name
- Switch passthrough formats off one by one, for devices that list
  formats they can't decode (DTS on the Poseidon D80)
- Decoded surround on the passthrough route comes out as 7.1, not stereo
- Output settings stay with the device when its HDMI profile changes
- The system's output is given back to the passthrough device on closing
- The info panel steps aside while the output popup is open

* Sat Sep 26 2026 myviewsontech - 0.6.6-1
- New idle screen: a dashed drop area that opens a file chooser when
  clicked, and the supported video and audio formats in two columns
- 8K video is labeled 8K
- Recommends zenity, for browsing from the idle screen

* Sat Sep 26 2026 myviewsontech - 0.6.5-1
- Drag the picture to move the window, with a mouse or a finger; a tap
  without moving still shows or hides the controls on touchscreens
- Every run saves a log to ~/.local/state/visual-player/last.log

* Sat Sep 26 2026 myviewsontech - 0.6.4-1
- Every audio format is named with its channels on the audio chip and
  badges, like "Opus Stereo" or "Dolby Digital 5.1"

* Sat Sep 26 2026 myviewsontech - 0.6.3-1
- Idle screen with a welcome line, the picture and sound formats Visual
  Player handles, and a hint to drop a video on the window
- Audio named the way a soundbar would, like "Dolby Digital 5.1" or
  "Stereo", on the audio chip, badges, and track notice

* Sat Sep 26 2026 myviewsontech - 0.6.2-1
- Large interface size by default
- The audio chip always shows the codec and channels, like "AC-3 5.1",
  for information only
- The info button also shows the format badges
- mpv's own messages no longer appear for audio tracks, seeking, and
  volume
- Requires pw-dump and pactl, which Visual Player now relies on

* Sat Sep 26 2026 myviewsontech - 0.6.1-1
- Opening from the app launcher shows a window instead of quitting, with
  an idle screen until a video is dropped on it
- The terminal command is now visualplayer, instead of vplay

* Sat Sep 26 2026 myviewsontech - 0.6.0-1
- Passthrough straight to the HDMI port, chosen at startup, for Dolby
  TrueHD and E-AC-3 Atmos on receivers and soundbars
- Format badges when a file starts
- Audio chip with the current track, and a notice when it changes
- Choosing an output switches the system's output too
- Volume next to the speed control
- Exact text measuring, HDMI screen names, and mpv's own seek bar
  switched off

* Sat Sep 26 2026 myviewsontech - 0.5.0-1
- Menus for audio and subtitle tracks, and for chapters and the playlist
- Settings menu with saved settings, including interface size
- Picture-in-picture
- Touch screen support, detected automatically

* Sat Sep 26 2026 myviewsontech - 0.4.0-1
- Outputs: sound and screen detection with real device names, HDMI and
  DisplayPort told apart, downmix reporting, an output popup for
  switching devices, and passthrough offered only where it works

* Sat Sep 26 2026 myviewsontech - 0.3.0-1
- Info panel: video, audio, subtitles, and a plain-language status line,
  with Dolby Vision profiles, tone mapping, and source details

* Sat Sep 26 2026 myviewsontech - 0.2.0-1
- Visual Player's own interface: top bar, playback row, chapter seek bar,
  tools row with volume slider, and auto-hide

* Fri Sep 25 2026 myviewsontech - 0.1.0-1
- First package: launcher, settings, key bindings, and starter script
