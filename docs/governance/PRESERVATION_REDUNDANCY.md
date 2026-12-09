# Preservation Redundancy Recommendation — F-016

## Current state

Execution 10 established local preservation at `C:\Users\Maniesh\Documents\RapidTally-Preservation\execution-010\`. All preservation manifests verified (222+ files, all SHA-256 hashes confirmed). Git bundle recovery demonstrated into an isolated test repository.

However, all preservation copies reside on the same device as the repository. This is **local persistence**, not **independent backup redundancy**. A drive failure would lose all preservation copies.

## Options assessment (no external access or upload)

### Option 1 — Secondary physical storage

Copy the entire preservation directory to an external USB drive, secondary internal drive, or separate partition.

| Factor | Assessment |
|---|---|
| Protection against drive failure | Yes (if drive is separate physical media) |
| Protection against site loss | No (same physical location) |
| Protection against malware/ransomware | Partial (if drive is disconnected after copy) |
| Owner authorization required | Yes (to designate destination and initiate copy) |
| Can be performed in this execution | No (no upload/transfer authorized) |

### Option 2 — Independently controlled backup location

Copy to a network-attached storage (NAS), separate server, or independently controlled system.

| Factor | Assessment |
|---|---|
| Protection against drive failure | Yes |
| Protection against site loss | Depends on NAS location |
| Protection against malware/ransomware | Yes (if separate credentials/system) |
| Owner authorization required | Yes |
| Can be performed in this execution | No |

### Option 3 — Encrypted cloud storage

Upload encrypted preservation archives to owner-approved cloud storage.

| Factor | Assessment |
|---|---|
| Protection against drive failure | Yes |
| Protection against site loss | Yes |
| Protection against malware/ransomware | Yes (if encryption keys stored separately) |
| Owner authorization required | Yes (cloud provider, credentials, encryption) |
| Can be performed in this execution | **No** — uploading artifacts is not authorized |

### Option 4 — Git bundles and worktree archives

Git bundles and complete worktree archives already exist in preservation checkpoints. These are compact, self-describing, and recoverable with standard Git.

| Factor | Assessment |
|---|---|
| Already implemented | Yes |
| Recovery demonstrated | Yes (Execution 11 isolated test) |
| Hash manifests included | Yes |
| Recovery instructions included | Yes |

## Recommended implementation sequence

1. **Owner designates a secondary backup destination** (external drive, NAS, or approved cloud storage)
2. **Copy entire preservation directory** to the designated location
3. **Verify all SHA-256 hashes** at the destination
4. **Store recovery instructions** with the backup
5. **Schedule periodic restoration testing** (e.g., quarterly) to confirm backups remain readable

## Classification

F-016 (preservation redundancy) is **NOT a charter-ratification blocker**. The preservation is verified and recoverable locally. Independent replication is a recommended hardening measure pending owner action.

## What must NOT be included in any backup package

- Credentials, tokens, or personal access tokens
- Private accounting data or customer `.QBW`/`.QBB` files
- Restricted research material
- Any secrets or confidential information

All preservation packages contain only governance documentation, repository source code, and publicly releasable project artifacts.
