# Wisp VPN Preview 2.3.11-wisp.8 · Graphite 03

Signed Android ARM64 Preview. See START-HERE-RU.md and BUILD-VALIDATION.json for build and test results. Playstore version code 4000758. The following historical notes describe previous releases.

# Wisp VPN Preview — delta updates (wisp.6)

Wisp VPN is a GPL-3.0 derivative of v2rayNG by 2dust and its contributors.
Users supply their own server links and subscriptions. Original attribution,
LICENSE, notices and third-party licenses are retained.

## Update the tested Preview installation

This build keeps the application ID and retained signing key from wisp.3.
Install it over Wisp VPN Preview without uninstalling; existing profiles and
settings are kept. The earlier wisp.1/wisp.2 application has a different
identity and cannot be updated with this key.

## Identity history

This version uses application ID `com.wispvpn.preview` (F-Droid:
`com.wispvpn.preview.fdroid`) and the name **Wisp VPN Preview**.
Version: `2.3.11-wisp.6`; Play Store version code: `4000756`.
The Kotlin/JNI namespace remains `com.v2ray.ang`.

The previous workspace was reset and the wisp.1/wisp.2 debug signing key was
not recoverable from its APK or source snapshot. This build therefore uses a
new key and a separate application ID. It installs alongside the working Wisp;
it does not update it or share its stored settings. Keep the old app installed
and add/import your links into Preview. Android permits one active VPN at a
time. This APK is a test build.

The new signing key and its password are saved in a separate private archive;
they are deliberately excluded from this public source archive. Retain them
for future Preview updates. The certificate fingerprint is recorded in
BUILD-VALIDATION.json. The existing CI debug workflow generates a temporary
key unless you configure it to use the retained key; its default output cannot
update this signed Preview build. Do not replace a working installation with
an APK signed by a different certificate.

## Changes in wisp.6 — smaller OTA downloads

Optional schema-v1 assets[abi].deltas entries select an exact historical APK by
installed versionCode, size and SHA-256. wisp.5 still downloads wisp.6 in full;
only wisp.6 and later can use patches for subsequent releases.

The installed APK is read without modification. A bounded checksum-verified
.wdelta reconstructs the exact new signed APK in private cache. The existing
size/SHA-256/package/version/minSdk/signing-identity checks run before promotion
and again before installation. The normal Android installer is retained.

Missing, unsuitable, corrupt or unavailable deltas fall back to full APK. Owner
cancellation removes partial files and never starts a fallback download. Split
APK installations take the full-APK path. No push messaging is added.

The Python generator copies unchanged compressed ZIP entry payloads and deflates
bounded literal byte ranges. It preserves local headers, APK signing blocks and
central directory byte for byte. It never repacks or resigns an APK on the phone.
The publisher validates every patch by replaying against a historical Wisp APK
and validating both base and target signing identity/package/version/ABI before
advancing the channel. Full APK and corresponding source remain required.

## Changes in wisp.5 — Preview OTA

- Updates are checked in the background after main initialization. A new version
  is offered on Home and in Settings/Updates. There is no automatic APK download.
- The update screen downloads a versioned GitHub release asset, displays progress,
  supports cancellation, verifies SHA-256 and package identity, and opens Android's
  installer after another verification. Android may require allowing Wisp as an
  installation source. No silent installation or settings/profile migration is added.
- The channel is
  `https://raw.githubusercontent.com/MadStickers/wisp-updates/main/channels/preview.json`.
  It is separate from the legacy 1.0.x `update.json` and requires schema v1,
  package `com.wispvpn.preview` and the retained Preview signing certificate.
- Version comparisons use the installed package's actual Android versionCode,
  including split-APK overrides, rather than the base Gradle versionCode.
- Files are streamed with a size bound into private cache, checked before promotion,
  and removed on failure/cancellation. A cached APK is rechecked before every install.
- Only HTTPS GitHub release URLs in the Wisp repository are accepted; redirects
  remain on GitHub-controlled HTTPS asset hosts. Network work stays off the UI thread
  and is cancelled with the owning ViewModel. Direct access can fall back to the
  existing local core HTTP proxy.
- The `ota-channel` folder contains the release publisher and its GitHub workflow.
  The workflow verifies signed APKs before advancing the public manifest. Signing
  keys are not sent to GitHub. Preview releases must remain prereleases so the old
  1.0.x stable latest channel is preserved.
- The first OTA-capable APK must be installed manually over wisp.3/wisp.4 Preview.
  The channel targets the Playstore Preview package. F-Droid uses a different package
  identity and is intentionally rejected by this channel; no F-Droid binary is published.

See BUILD-VALIDATION.json for completed checks, publication state and the exact
Not run list. A compile and JVM tests do not verify Android installer/permission
UI or real-phone VPN operation.

## Changes from wisp.3

- A visible delete button beside each server opens a single-server confirmation.
  Selection and deletion have separate accessibility actions.
- Deletion uses the server GUID, including when two entries have the same name.
  Other servers and subscription/group records are kept.
- A selected server can be removed when disconnected, including the last server.
  The selected GUID is refreshed from storage after removal.
- The running selected server is protected. The guard is checked again before
  persistence so starting the VPN while confirmation is open cannot delete it.
- Stale/blank GUIDs are ignored. Storage failures are logged and reported without
  clearing the selection in the ViewModel; coroutine cancellation is preserved.

The earlier wisp.4 hotfix did not include OTA. Its deletion behavior is retained.
The now-accessible MadStickers/wisp-updates repository supplies the new Preview
channel; the old 1.0.x channel remains separate.

The source includes the preceding patch plus `wisp4-delete-fix.patch` against
the delivered wisp.3 snapshot. See BUILD-VALIDATION.json for current results.

## Earlier interface work

- Settings has one entry in the bottom navigation; the header menu is removed.
- Home displays the current server as information. Choose/add servers and
  manage subscriptions in Servers. App routing has its own navigation entry.
- Settings contains appearance and About; advanced networking remains behind
  three taps on the version in About.
- Off: neutral button with a power glyph. Running: green button with a checked
  shield and matching halo. Status remains driven by actual service messages;
  running does not claim that an external server or website is reachable.
- Every foreground-notification mode uses a monochrome Wisp mark.
- Package labels are cached for the process lifetime, preloaded after main
  initialization, invalidated on package add/remove/change and keyed by locale.
  Permissions are no longer enumerated just to display applications. Selection
  is never stored in this metadata cache; callers receive independent copies.
- Subscriptions use Wisp cards, an explicit empty state and direct manual
  refresh. Editing keeps optional technical fields in a collapsible section.
- The scanner uses Wisp chrome, a rounded camera viewport and an explicit
  image-import button. Camera decoding and protocol import use the original
  owners and implementations.

No premium service, fabricated flags, speed readings, kill switch or automatic
protocol feature is added. Core, VPN routing and native protocol handling have
not been changed by this interface cleanup.

## Provenance and build

- Upstream v2rayNG 2.3.11: `e1b73f2fa8487dfc303da52d109719c1e32386b4`.
- Previous delivered Wisp source: `b6c04ac0472c438a8f7afa6e660ba15080b9a34a`.
- AndroidLibXrayLite: `1f3e2c5df1c248ed42630cee2bf747643d303ecc`.
- HEV: `d9dca26c7ad0e494492244f0309e80ee583e739e`.

The Android project is in `V2rayNG/`. Tool/dependency versions are those in the
project and upstream workflow reference. Java 21, Android SDK 37 and NDK
30.0.16248370 were used locally. HEV was rebuilt for all four upstream ABIs.
The unchanged Xray AAR came from upstream AndroidLibXrayLite Build run
38108080779, artifact 11691085463, built at the pinned revision above.
Generated native binaries and the signing key are excluded from public source.
For a source snapshot without native Git metadata, export `REV_ID=d9dca26`
when running `compile-hevtun.sh` so its version banner records the HEV revision.
The source snapshot includes recursive native source trees and a patch against
upstream; it does not contain the original Wisp Git history.

Build with `:app:assemblePlaystoreDebug` from `V2rayNG/`, after generating the
native inputs. Use `-PABI_FILTERS=arm64-v8a` to limit the APK architecture.
To reuse the retained key, pass Android's injected signing properties:
`android.injected.signing.store.file`, `android.injected.signing.store.password`,
`android.injected.signing.key.alias`, and `android.injected.signing.key.password`.
Read the private signing archive for their values; never publish that archive
in a public repository.

See BUILD-VALIDATION.json for completed checks and the exact Not run list.
Automated checks do not establish VPN connectivity, camera operation, TalkBack
behavior or measured load time on the user's phone. An Android software
emulator could not be used for dependable UI validation in this environment.
Wisp is not an official v2rayNG or Xray release.
