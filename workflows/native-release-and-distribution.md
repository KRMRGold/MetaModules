---
id: native-release-and-distribution
name: Native Release and Distribution
type: specialized-workflow
version: "0.2.0"
related: [ci-cd-pipeline, docker-portable-deployment, data-lifecycle-and-recovery, testing-and-verification, cybersecurity-and-secure-engineering]
purpose: Prepare native desktop installers and portable packages, verify recipient installation and updates, and plan release notes and distribution.
use_when: Distribute a native Windows installer, signed macOS package, or Linux build, or plan release notes, upgrade, uninstall, update channels, and rollback.
---

# Native Release and Distribution

Use this workflow to get a native application from a verified build to a usable download. Start with the audience, supported targets, and the installation experience they need.

## 1. Choose what to ship

- Inspect the accepted app version, source revision, existing packaging, dependency locks, and supported operating systems and CPU architectures. List prerequisites and decide whether an installer, portable package, or store distribution fits each target.
- Decide the installation scope, data location, and update path. Use the platform or framework's supported packaging and update mechanisms where they fit. Check signing, trust, and any notarization requirements for the actual channel early.
- Choose a release channel and the intended recipient flow. Keep internal test builds, previews, and stable releases identifiable, and define who can promote an artifact.

## 2. Prepare the release candidate

- Build from an exact source revision with the declared toolchain. Give each artifact a distinct version and target. Record its final filename, digest, signing status, and build evidence after packaging and signing are complete.
- Inventory what's inside the package. Include required runtimes, license notices, and recipient instructions. Check that development credentials, test data, and private files are absent. Protect signing credentials and use the approved signer or trusted packaging route.
- Write release notes for the recipient. Include meaningful changes, supported targets, installation or upgrade steps, compatibility limits, and a recovery path when a change affects existing users.

## 3. Test the recipient experience

- Before attempting a clean install, verify that the exact installer can access its full payload. For offline delivery, check that every required file is embedded or included in the planned download. For a download-on-install bootstrapper, verify retrieval and artifact integrity through the intended channel or an authorized staging equivalent from an empty cache. If the payload check fails, record clean installation as blocked and report packaged-app startup separately.
- On a clean environment representative of each supported target, use the exact package intended for release. Test download or transfer, integrity verification, installation, launch, an essential app operation, and exit. Test offline use or standard-user installation when promised.
- Upgrade from supported earlier versions with representative user data. Check that settings and data survive, including across interrupted installs or failed updates where relevant. Test uninstall and reinstall, and confirm which app-owned files and user data the uninstall policy retains.
- For an updater, verify that it selects the right artifact for the target and channel, authenticates it before installation, and handles interruption and retry. Confirm whether the last accepted app can open upgraded data before proposing binary rollback. Use a tested restore path when data formats are incompatible.
- Record the artifact identity, environment, exact checks, and observed results. Distinguish native testing, emulation, and unverified targets. A passing build alone leaves the recipient workflow unverified.

## 4. Prepare publication and recovery

- Present the candidate artifacts, release notes, verified targets, known limitations, and recovery plan for review. Treat tags, public release creation, and uploads as separate actions that require explicit authorization.
- When publication is authorized, promote the verified artifact and check that the download and release notes match the accepted candidate. Define who can pause rollout, withdraw a faulty artifact, or direct users to a compatible recovery path.

## Related guidance

- Use [CI/CD Pipeline](ci-cd-pipeline.md) to automate build, packaging, and promotion checks. Use [Docker and Portable Deployment](docker-portable-deployment.md) when a container is the intended delivery format or part of a hybrid release.
- Use [Data Lifecycle and Recovery](../modules/data-lifecycle-and-recovery.md) for format migrations, backup, and restore. Use [Testing and Verification](../modules/testing-and-verification.md) to choose recipient and regression checks.
- Use [Cybersecurity and Secure Engineering](../modules/cybersecurity-and-secure-engineering.md) for decisions about distribution integrity, update channels, and signing credentials.

Use the official documentation for the chosen target and release channel. [Windows packaging overview](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/packaging/) · [Apple notarization guidance](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution)
