---
id: data-lifecycle-and-recovery
name: Data Lifecycle and Recovery
type: specialized
version: "0.2.0"
related: [Development-State-Machine-Workflow, testing-and-verification, cybersecurity-and-secure-engineering]
purpose: Protect saved data through compatible migrations, recoverable upgrades, consistent backups, and tested restoration.
use_when: Plan how to migrate older workspace files, databases, or settings, or design backups, restore testing, export, retention, deletion, or data rollback.
---

# Data Lifecycle and Recovery

Apply this guidance when an app changes the format, location, ownership, or lifetime of persistent data. Scale the work to how hard the data is to replace and how many users or systems depend on it.

## Establish what must survive

- Identify the authoritative stores, supported data versions, and all writers. Include assets, attachments, settings, and external references where losing them would make a workspace unusable. Identify generated data that can be rebuilt.
- Define what users need to keep, export, delete, and recover. Agree on acceptable data loss and recovery time when those limits affect the design.
- State which app versions can safely open each format. Decide how to handle older, newer, corrupt, or partially written data. Keep unsupported data intact and offer a safe path for opening or exporting it where possible.

## Protect existing data during changes

- Establish a known-good recovery point before changing live data. Use a storage-engine snapshot or coordinate writers so the backup captures consistent data. Include the dependencies needed to reopen it, and keep the recovery copy outside the paths the migration can overwrite.
- Make migration steps explicit and scoped to the source and target versions. Use a transaction where the storage engine supports the entire change. For a file-based workspace, consider writing and validating a staged copy while the original remains available. Coordinate concurrent writers before switching to the new state.
- Commit the format version and migrated data together when the storage engine supports it. When the migration spans multiple stores, record durable progress and mark it complete only once the data and required assets are ready. Make retries resume safely or start over from an intact source. Check repeated startup, duplicate writes, and interruption at the final switch.
- Distinguish rolling back application code from recovering data. Confirm whether the earlier app can read the new format. If recovery would use an older snapshot, explain which newer writes could be lost and how to preserve or reconcile them before restoring.

## Verify the recovery path

- Run the upgrade on disposable fixtures from each supported source version. Check representative records, relationships, settings, and attachments through the app's normal open, save, and reopen flow.
- Exercise a second run and simulated interruptions. Include failed writes, unavailable or corrupt backups, and concurrent access where relevant. Verify that an incomplete migration cannot be mistaken for a successful one.
- Restore into a separate location, then open the restored data and confirm it is usable. Test recovery of associated assets and required keys or configuration where relevant. A file's checksum can verify its bytes. The restore exercise checks whether those bytes are sufficient to resume work.
- Record the versions tested, recovery point, expected loss if a rollback is needed, commands or user steps, and observed results. Set retention and access rules for backups and exports so recoverability and privacy requirements can both be met.

## Independent project backups

Keep at least one dated, recoverable backup outside the agent's writable scope or on a disconnected device; ideally retain multiple generations and a separate access boundary from the hosting provider. A synchronized mirror alone is not a backup: remote deletion or rewritten history must not erase older copies. For Git, use a mirror clone or verified bundle for committed refs/history; separately preserve intended uncommitted/untracked files, LFS objects, submodule repositories, wiki, release assets and other hosting metadata as applicable. Report exclusions. Verify the exact snapshot by restoring to a new disposable location and checking refs, objects and the expected checkout; never overwrite the working repository during a restore exercise. Protect backups of private repositories and credentials from unauthorized access.

For GitHub, use active default-branch protection against force pushes and branch deletion with no agent bypass where available. Do not require PRs solely for backup protection. Administration/deletion permissions must be separate from agent development credentials. Rulesets do not prevent an authorized owner from changing settings or deleting the whole repository; independent backups address that failure mode. References: [GitHub rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets), [GitHub backup guidance](https://docs.github.com/en/repositories/archiving-a-github-repository/backing-up-a-repository).

## Example

For an upgrade that adds stable IDs to a local workspace, keep a recoverable copy of the old workspace and its attachments. Verify that the upgrade preserves links between records. Interrupt it before the switch, restart to confirm safe retry, and open a restored copy in the old app to verify the fallback.

## Related guidance

- Use [Development State Machine Workflow](../workflows/Development-State-Machine-Workflow.md) to plan and accept the change.
- Use [Testing and Verification](testing-and-verification.md) to design and record regression, failure, and restore checks.
- Use [Cybersecurity and Secure Engineering](cybersecurity-and-secure-engineering.md) for access control, retention, and protection of backup or export data.

## References

SQLite's Online Backup API is one example of a storage-native way to capture a consistent live snapshot. [SQLite Backup API](https://www.sqlite.org/backup.html)

NIST's contingency planning guide provides background for deciding recovery priorities and exercising recovery procedures. [NIST SP 800-34 Rev. 1](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final)
