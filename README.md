# APP 3.3.9 r1

Unofficial stability build based on [pxx917144686/APP at db71d8f](https://github.com/pxx917144686/APP/tree/db71d8f39605a0f66232e47b4bccc5981797e7c2). The [Actions builds](../../actions) contain the full patched source and unsigned IPA. No signing material or release publishing is used.

The ownership cache only records a Boolean. A store property list can include binary and date values that cannot be represented by JSONSerialization. The live response remains available for the current transaction. Legacy cached payloads are ignored. The patch also removes a redundant unlocked read, rejects superseded download attempts, respects disabled activity settings before preparing icons, and avoids exiting before a pending fatal signal can be delivered. Build number 2 distinguishes this from upstream build 1.

Run `python3 tools/ownership-test.py`, `make ipa` and `/bin/zsh tools/download-harness/run.sh` in the extracted source root on macOS with Xcode. The cache checks use synthetic data and the download harness uses local HTTP fixtures. Device verification is separate.
