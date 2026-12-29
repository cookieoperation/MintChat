<!--
SPDX-FileCopyrightText: 2019-Present Christian Kußowski
SPDX-FileCopyrightText: 2019-Present Contributors to FluffyChat

SPDX-License-Identifier: AGPL-3.0-or-later
-->

# MintChat

MintChat is a private Matrix chat client for the Sandridge family and invited
friends. It is based on the open-source FluffyChat project and retains its
upstream licensing and attribution.

## Features

- Send messages, images, and files
- Voice messages and video calls
- Location sharing and push notifications
- Private and group chats
- Group moderation and room management
- Spaces, custom emotes, and stickers
- End-to-end encryption and encrypted chat backup
- Emoji verification and cross-signing

## Building

MintChat is built with [Flutter](https://flutter.dev) and Rust.

1. Install Flutter and Rust.
2. Clone this repository.
3. Run `flutter pub get`.
4. Run locally with `flutter run`, or build for your platform with the
   appropriate `flutter build` command.

For web builds, run `./scripts/prepare-web.sh` before building.

## Upstream acknowledgements

MintChat is derived from [FluffyChat](https://github.com/krille-chan/fluffychat).
The original project, its contributors, design work, translations, and
dependencies remain credited under their respective licenses. Please retain
the copyright notices in source files when redistributing this project.
