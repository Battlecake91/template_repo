# Database / persistent storage profile

Identify authoritative data store, schema/version, ownership, retention, paths, units and concurrency model. Distinguish unknown/missing from zero or false. Preserve user data, histories, access boundaries, compatibility and source of truth.

Use versioned, transactional where possible, repeatable/resumable migrations. Plan backup, restore validation and compatibility before irreversible changes. Never reset a database, delete snapshots or replace data to hide a schema defect. Protect against races, stale approval, duplicate processing and partial failures. Verify actual persisted state, not only successful API response.

Test destructive behavior only with disposable data and isolated targets. Validate restart, interruption, recovery, idempotency, concurrent transitions and failure paths. Live deletion, retention changes and destructive storage operations require specific approval. Rollback must account for newly created user data.
